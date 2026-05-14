"""
ImageMind - Core metadata extraction module.
Extracts EXIF, GPS, color statistics, and format information from images.
"""

import os
import struct
import math
from datetime import datetime
from collections import Counter
from typing import Dict, List, Optional, Any, Tuple

try:
    from PIL import Image, ImageStat
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False


class ImageMetadataExtractor:
    """Extract comprehensive metadata from image files."""

    # Common EXIF tags mapping
    EXIF_TAGS = {
        0x010F: "Make",
        0x0110: "Model",
        0x0112: "Orientation",
        0x011A: "XResolution",
        0x011B: "YResolution",
        0x0131: "Software",
        0x0132: "DateTime",
        0x8769: "ExifIFD",
        0x8825: "GPSInfo",
        0xA002: "ExifImageWidth",
        0xA003: "ExifImageHeight",
        0x920A: "FocalLength",
        0x9209: "Flash",
        0xA405: "FocalLengthIn35mmFilm",
        0xA433: "LensMake",
        0xA434: "LensModel",
        0x829A: "ExposureTime",
        0x829D: "FNumber",
        0x8827: "ISOSpeedRatings",
        0x9207: "MeteringMode",
        0x9208: "LightSource",
        0xA001: "ColorSpace",
        0xA002: "PixelXDimension",
        0xA003: "PixelYDimension",
    }

    GPS_TAGS = {
        0x0001: "GPSLatitudeRef",
        0x0002: "GPSLatitude",
        0x0003: "GPSLongitudeRef",
        0x0004: "GPSLongitude",
        0x0005: "GPSAltitudeRef",
        0x0006: "GPSAltitude",
    }

    def __init__(self, image_path: str):
        """Initialize extractor with image path.

        Args:
            image_path: Path to the image file.
        """
        self.image_path = image_path
        self._image = None
        self._exif_data = None
        self._gps_data = None

    def _load_image(self) -> bool:
        """Load the image using Pillow.

        Returns:
            True if image loaded successfully, False otherwise.
        """
        if not HAS_PILLOW:
            return False
        if self._image is None:
            try:
                self._image = Image.open(self.image_path)
            except Exception:
                return False
        return True

    def extract_all(self) -> Dict[str, Any]:
        """Extract all available metadata from the image.

        Returns:
            Dictionary containing all extracted metadata.
        """
        result = {
            "file_info": self.extract_file_info(),
            "basic_info": self.extract_basic_info(),
            "color_analysis": self.extract_color_analysis(),
            "exif_data": self.extract_exif(),
            "gps_data": self.extract_gps(),
        }
        return result

    def extract_file_info(self) -> Dict[str, Any]:
        """Extract basic file information.

        Returns:
            Dictionary with file size, type, and modification time.
        """
        info = {}
        try:
            stat = os.stat(self.image_path)
            info["file_size_bytes"] = stat.st_size
            info["file_size_human"] = self._human_readable_size(stat.st_size)
            info["file_extension"] = os.path.splitext(self.image_path)[1].lower()
            info["file_name"] = os.path.basename(self.image_path)
            info["modified_time"] = datetime.fromtimestamp(stat.st_mtime).isoformat()
        except Exception:
            info["error"] = "Unable to read file info"
        return info

    def extract_basic_info(self) -> Dict[str, Any]:
        """Extract basic image information (dimensions, format, mode).

        Returns:
            Dictionary with width, height, format, mode, etc.
        """
        info = {}
        if not self._load_image():
            info["error"] = "Unable to load image (Pillow required)"
            return info

        try:
            info["width"] = self._image.width
            info["height"] = self._image.height
            info["format"] = self._image.format or "Unknown"
            info["mode"] = self._image.mode
            info["aspect_ratio"] = round(self._image.width / max(self._image.height, 1), 2)
            info["megapixels"] = round(self._image.width * self._image.height / 1_000_000, 2)
            info["is_animated"] = hasattr(self._image, "n_frames") and self._image.n_frames > 1
            if info["is_animated"]:
                info["frame_count"] = getattr(self._image, "n_frames", 1)
            info["has_transparency"] = self._image.mode in ("RGBA", "LA", "PA", "P")
        except Exception as e:
            info["error"] = str(e)
        return info

    def extract_color_analysis(self) -> Dict[str, Any]:
        """Analyze color distribution and statistics.

        Returns:
            Dictionary with dominant colors, brightness, contrast, etc.
        """
        analysis = {}
        if not self._load_image():
            analysis["error"] = "Unable to load image (Pillow required)"
            return analysis

        try:
            # Convert to RGB for consistent analysis
            rgb_image = self._image.convert("RGB")
            stat = ImageStat.Stat(rgb_image)

            # Per-channel statistics
            analysis["per_channel"] = {}
            channel_names = ["red", "green", "blue"]
            for i, name in enumerate(channel_names):
                channel_data = [c for c in stat.mean]
                if i < len(channel_data):
                    analysis["per_channel"][name] = {
                        "mean": round(stat.mean[i], 2),
                        "median": round(stat.median[i], 2),
                        "stddev": round(stat.stddev[i], 2),
                        "min": stat.extrema[i][0],
                        "max": stat.extrema[i][1],
                    }

            # Overall brightness (luminance)
            pixels = list(rgb_image.getdata())
            if pixels:
                brightness_values = [
                    0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2] for p in pixels
                ]
                avg_brightness = sum(brightness_values) / len(brightness_values)
                analysis["brightness"] = {
                    "average": round(avg_brightness, 2),
                    "classification": self._classify_brightness(avg_brightness),
                    "min": round(min(brightness_values), 2),
                    "max": round(max(brightness_values), 2),
                }

                # Contrast (standard deviation of brightness)
                if len(brightness_values) > 1:
                    mean_b = avg_brightness
                    variance = sum((b - mean_b) ** 2 for b in brightness_values) / len(brightness_values)
                    contrast = math.sqrt(variance)
                    analysis["contrast"] = {
                        "value": round(contrast, 2),
                        "classification": self._classify_contrast(contrast),
                    }

            # Dominant colors (simplified k-means-like sampling)
            analysis["dominant_colors"] = self._find_dominant_colors(rgb_image, top_n=5)

            # Color temperature estimation
            r_mean = stat.mean[0] if len(stat.mean) > 0 else 0
            b_mean = stat.mean[2] if len(stat.mean) > 2 else 0
            if r_mean + b_mean > 0:
                temp_ratio = r_mean / max(b_mean, 1)
                analysis["color_temperature"] = {
                    "ratio": round(temp_ratio, 2),
                    "estimation": "warm" if temp_ratio > 1.2 else ("cool" if temp_ratio < 0.8 else "neutral"),
                }

            # Saturation analysis
            saturation_values = []
            for p in pixels[:10000]:  # Sample for performance
                r, g, b = p[0] / 255.0, p[1] / 255.0, p[2] / 255.0
                cmax = max(r, g, b)
                cmin = min(r, g, b)
                if cmax > 0:
                    saturation_values.append((cmax - cmin) / cmax)
            if saturation_values:
                avg_sat = sum(saturation_values) / len(saturation_values)
                analysis["saturation"] = {
                    "average": round(avg_sat, 2),
                    "classification": self._classify_saturation(avg_sat),
                }

        except Exception as e:
            analysis["error"] = str(e)
        return analysis

    def extract_exif(self) -> Dict[str, Any]:
        """Extract EXIF metadata from the image.

        Returns:
            Dictionary with EXIF data.
        """
        if not self._load_image():
            return {"error": "Unable to load image"}

        if self._exif_data is not None:
            return self._exif_data

        exif = {}
        try:
            raw_exif = self._image._getexif()
            if raw_exif:
                for tag_id, value in raw_exif.items():
                    tag_name = self.EXIF_TAGS.get(tag_id, f"Tag_{tag_id:04X}")
                    # Convert bytes to string where appropriate
                    if isinstance(value, bytes):
                        try:
                            value = value.decode("utf-8", errors="replace").strip("\x00")
                        except Exception:
                            value = value.hex()
                    elif isinstance(value, (int, float)):
                        value = value
                    elif isinstance(value, tuple):
                        value = list(value)
                    exif[tag_name] = value
        except (AttributeError, Exception):
            exif = {"info": "No EXIF data found"}
        self._exif_data = exif
        return exif

    def extract_gps(self) -> Dict[str, Any]:
        """Extract GPS coordinates from EXIF data.

        Returns:
            Dictionary with latitude, longitude, and altitude if available.
        """
        exif = self.extract_exif()
        if "error" in exif or "GPSInfo" not in exif:
            return {"info": "No GPS data found"}

        if self._gps_data is not None:
            return self._gps_data

        gps = {}
        try:
            gps_info = exif.get("GPSInfo", {})
            if isinstance(gps_info, dict):
                lat = gps_info.get(2)  # GPSLatitude
                lat_ref = gps_info.get(1)  # GPSLatitudeRef
                lon = gps_info.get(4)  # GPSLongitude
                lon_ref = gps_info.get(3)  # GPSLongitudeRef
                alt = gps_info.get(6)  # GPSAltitude
                alt_ref = gps_info.get(5)  # GPSAltitudeRef

                if lat and lon:
                    gps["latitude"] = self._convert_gps_coordinate(lat)
                    if lat_ref == "S":
                        gps["latitude"] = -gps["latitude"]
                    gps["longitude"] = self._convert_gps_coordinate(lon)
                    if lon_ref == "W":
                        gps["longitude"] = -gps["longitude"]
                    gps["latitude_ref"] = lat_ref
                    gps["longitude_ref"] = lon_ref

                if alt:
                    gps["altitude"] = float(alt[0]) / max(float(alt[1]), 1)
                    if alt_ref == 1:
                        gps["altitude"] = -gps["altitude"]

                if "latitude" in gps and "longitude" in gps:
                    gps["google_maps_link"] = (
                        f"https://www.google.com/maps?q={gps['latitude']},{gps['longitude']}"
                    )
        except Exception:
            gps = {"info": "GPS data present but could not be parsed"}
        self._gps_data = gps
        return gps

    def _find_dominant_colors(self, image: Any, top_n: int = 5) -> List[Dict[str, Any]]:
        """Find dominant colors using color quantization.

        Args:
            image: PIL Image in RGB mode.
            top_n: Number of top colors to return.

        Returns:
            List of dicts with color hex, rgb, and percentage.
        """
        try:
            # Resize for performance
            small = image.resize((64, 64), Image.LANCZOS if hasattr(Image, "LANCZOS") else Image.BILINEAR)
            pixels = list(small.getdata())
            total = len(pixels)

            # Simple color bucketing (reduce to 4-bit per channel)
            buckets = Counter()
            for r, g, b in pixels:
                bucket = (r >> 4, g >> 4, b >> 4)
                buckets[bucket] += 1

            top_buckets = buckets.most_common(top_n)
            colors = []
            for (br, bg, bb), count in top_buckets:
                r, g, b = br << 4 | 0x8, bg << 4 | 0x8, bb << 4 | 0x8
                hex_color = f"#{r:02x}{g:02x}{b:02x}"
                percentage = round(count / total * 100, 1)
                colors.append({
                    "hex": hex_color,
                    "rgb": [r, g, b],
                    "percentage": percentage,
                })
            return colors
        except Exception:
            return []

    @staticmethod
    def _convert_gps_coordinate(coord: tuple) -> float:
        """Convert GPS coordinate from DMS to decimal degrees.

        Args:
            coord: Tuple of (degrees, minutes, seconds).

        Returns:
            Decimal degree value.
        """
        try:
            d = float(coord[0])
            m = float(coord[1])
            s = float(coord[2])
            return d + m / 60.0 + s / 3600.0
        except (TypeError, IndexError, ZeroDivisionError):
            return 0.0

    @staticmethod
    def _human_readable_size(size: int) -> str:
        """Convert bytes to human-readable format.

        Args:
            size: Size in bytes.

        Returns:
            Human-readable size string.
        """
        for unit in ("B", "KB", "MB", "GB"):
            if abs(size) < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"

    @staticmethod
    def _classify_brightness(brightness: float) -> str:
        """Classify image brightness level.

        Args:
            brightness: Average brightness value (0-255).

        Returns:
            Classification string.
        """
        if brightness < 50:
            return "very_dark"
        elif brightness < 100:
            return "dark"
        elif brightness < 150:
            return "medium"
        elif brightness < 200:
            return "bright"
        else:
            return "very_bright"

    @staticmethod
    def _classify_contrast(contrast: float) -> str:
        """Classify image contrast level.

        Args:
            contrast: Standard deviation of brightness.

        Returns:
            Classification string.
        """
        if contrast < 30:
            return "low"
        elif contrast < 60:
            return "medium"
        elif contrast < 90:
            return "high"
        else:
            return "very_high"

    @staticmethod
    def _classify_saturation(saturation: float) -> str:
        """Classify image saturation level.

        Args:
            saturation: Average saturation value (0-1).

        Returns:
            Classification string.
        """
        if saturation < 0.15:
            return "desaturated"
        elif saturation < 0.35:
            return "muted"
        elif saturation < 0.55:
            return "moderate"
        elif saturation < 0.75:
            return "vivid"
        else:
            return "highly_vivid"
