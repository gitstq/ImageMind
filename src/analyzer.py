"""
ImageMind - Image content analysis module.
Provides intelligent content description based on visual features.
"""

import math
from typing import Dict, List, Any, Optional

try:
    from PIL import Image, ImageStat
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False


class ContentAnalyzer:
    """Analyze image content and generate intelligent descriptions."""

    def __init__(self, image_path: str):
        """Initialize analyzer with image path.

        Args:
            image_path: Path to the image file.
        """
        self.image_path = image_path
        self._image = None

    def _load_image(self) -> Optional[Any]:
        """Load image with Pillow.

        Returns:
            PIL Image or None if failed.
        """
        if not HAS_PILLOW:
            return None
        if self._image is None:
            try:
                self._image = Image.open(self.image_path).convert("RGB")
            except Exception:
                return None
        return self._image

    def analyze(self) -> Dict[str, Any]:
        """Perform comprehensive content analysis.

        Returns:
            Dictionary with analysis results.
        """
        return {
            "scene_type": self.classify_scene(),
            "composition": self.analyze_composition(),
            "texture": self.analyze_texture(),
            "color_harmony": self.analyze_color_harmony(),
            "quality_score": self.assess_quality(),
            "description": self.generate_description(),
        }

    def classify_scene(self) -> Dict[str, Any]:
        """Classify the likely scene type based on visual features.

        Returns:
            Dictionary with scene classification results.
        """
        img = self._load_image()
        if img is None:
            return {"type": "unknown", "confidence": 0}

        try:
            stat = ImageStat.Stat(img)
            width, height = img.size
            pixels = list(img.getdata())

            # Calculate features
            brightness = sum(stat.mean) / 3
            color_variance = sum(stat.stddev) / 3
            aspect = width / max(height, 1)

            # Sky detection (top portion bluer and brighter)
            top_strip = img.crop((0, 0, width, height // 4))
            top_stat = ImageStat.Stat(top_strip)
            top_blue_ratio = top_stat.mean[2] / max(sum(top_stat.mean[:2]), 1)

            # Green detection (nature)
            green_pixels = sum(1 for p in pixels[:5000] if p[1] > p[0] and p[1] > p[2])
            green_ratio = green_pixels / min(len(pixels), 5000)

            # Dark bottom detection (ground/indoor)
            bottom_strip = img.crop((0, height * 3 // 4, width, height))
            bottom_stat = ImageStat.Stat(bottom_strip)
            bottom_brightness = sum(bottom_stat.mean) / 3

            classifications = []

            # Outdoor / Nature
            if top_blue_ratio > 0.4 and brightness > 80:
                classifications.append(("outdoor", 0.7))
            if green_ratio > 0.3:
                classifications.append(("nature", 0.6))
            if top_blue_ratio > 0.5 and green_ratio > 0.2:
                classifications.append(("landscape", 0.5))

            # Indoor
            if brightness < 120 and color_variance < 40:
                classifications.append(("indoor", 0.5))

            # Night
            if brightness < 60:
                classifications.append(("night", 0.7))

            # Portrait-like (center brighter, edges darker)
            center = img.crop((width // 4, height // 4, width * 3 // 4, height * 3 // 4))
            center_stat = ImageStat.Stat(center)
            center_bright = sum(center_stat.mean) / 3
            if center_bright > brightness * 1.1 and color_variance > 30:
                classifications.append(("portrait", 0.4))

            # High contrast (graphic/design)
            if color_variance > 70:
                classifications.append(("graphic", 0.5))

            # Panorama (wide aspect ratio)
            if aspect > 1.8:
                classifications.append(("panorama", 0.6))

            if not classifications:
                classifications.append(("general", 0.3))

            best = max(classifications, key=lambda x: x[1])
            return {
                "type": best[0],
                "confidence": round(best[1], 2),
                "all_candidates": [
                    {"type": t, "confidence": round(c, 2)} for t, c in sorted(classifications, key=lambda x: -x[1])
                ],
            }
        except Exception:
            return {"type": "unknown", "confidence": 0}

    def analyze_composition(self) -> Dict[str, Any]:
        """Analyze image composition using rule of thirds and visual weight.

        Returns:
            Dictionary with composition analysis.
        """
        img = self._load_image()
        if img is None:
            return {"error": "Unable to analyze"}

        try:
            width, height = img.size
            pixels = list(img.getdata())

            # Rule of thirds analysis
            thirds_h = [height // 3, 2 * height // 3]
            thirds_v = [width // 3, 2 * width // 3]

            # Calculate brightness in each third
            regions = []
            for y_start in [0, height // 3, 2 * height // 3]:
                for x_start in [0, width // 3, 2 * width // 3]:
                    region = img.crop((x_start, y_start, x_start + width // 3, y_start + height // 3))
                    r_stat = ImageStat.Stat(region)
                    regions.append(sum(r_stat.mean) / 3)

            # Visual weight distribution
            center = img.crop((width // 4, height // 4, width * 3 // 4, height * 3 // 4))
            center_stat = ImageStat.Stat(center)
            center_brightness = sum(center_stat.mean) / 3

            avg_all = sum(regions) / len(regions)
            center_weight = center_brightness / max(avg_all, 1)

            # Edge darkness (vignette detection)
            edge_brightness = (regions[0] + regions[2] + regions[6] + regions[8]) / 4
            vignette = "present" if edge_brightness < avg_all * 0.85 else "absent"

            # Symmetry check (left vs right)
            left = img.crop((0, 0, width // 2, height))
            right = img.crop((width // 2, 0, width, height))
            left_stat = ImageStat.Stat(left)
            right_stat = ImageStat.Stat(right)
            symmetry = 1 - abs(sum(left_stat.mean) - sum(right_stat.mean)) / 765

            return {
                "center_weighted": center_weight > 1.05,
                "center_weight_ratio": round(center_weight, 2),
                "vignette": vignette,
                "symmetry_score": round(symmetry, 2),
                "symmetry": "high" if symmetry > 0.9 else ("moderate" if symmetry > 0.8 else "low"),
                "aspect_ratio_label": (
                    "square" if abs(width / max(height, 1) - 1) < 0.1
                    else "landscape" if width > height
                    else "portrait"
                ),
            }
        except Exception as e:
            return {"error": str(e)}

    def analyze_texture(self) -> Dict[str, Any]:
        """Analyze image texture characteristics.

        Returns:
            Dictionary with texture analysis.
        """
        img = self._load_image()
        if img is None:
            return {"error": "Unable to analyze"}

        try:
            # Convert to grayscale for texture analysis
            gray = img.convert("L")
            pixels = list(gray.getdata())
            width, height = gray.size

            # Calculate local contrast (texture complexity)
            total_gradient = 0
            sample_count = 0
            step = max(1, min(width, height) // 50)

            for y in range(0, height - step, step):
                for x in range(0, width - step, step):
                    idx = y * width + x
                    right_idx = idx + step
                    below_idx = (y + step) * width + x
                    if right_idx < len(pixels) and below_idx < len(pixels):
                        gx = abs(pixels[idx] - pixels[right_idx])
                        gy = abs(pixels[idx] - pixels[below_idx])
                        total_gradient += math.sqrt(gx ** 2 + gy ** 2)
                        sample_count += 1

            avg_gradient = total_gradient / max(sample_count, 1)

            # Smoothness check
            smooth_regions = 0
            total_checked = 0
            for y in range(0, height - 5, 10):
                for x in range(0, width - 5, 10):
                    region = gray.crop((x, y, x + 5, y + 5))
                    r_stat = ImageStat.Stat(region)
                    if r_stat.stddev[0] < 10:
                        smooth_regions += 1
                    total_checked += 1

            smooth_ratio = smooth_regions / max(total_checked, 1)

            return {
                "complexity": round(avg_gradient, 2),
                "classification": (
                    "smooth" if avg_gradient < 10
                    else "moderate" if avg_gradient < 25
                    else "detailed" if avg_gradient < 45
                    else "highly_detailed"
                ),
                "smoothness_ratio": round(smooth_ratio, 2),
                "estimated_texture": (
                    "photographic" if avg_gradient > 15 and smooth_ratio < 0.5
                    else "illustration" if avg_gradient < 15
                    else "mixed"
                ),
            }
        except Exception as e:
            return {"error": str(e)}

    def analyze_color_harmony(self) -> Dict[str, Any]:
        """Analyze color harmony and palette characteristics.

        Returns:
            Dictionary with color harmony analysis.
        """
        img = self._load_image()
        if img is None:
            return {"error": "Unable to analyze"}

        try:
            stat = ImageStat.Stat(img)
            pixels = list(img.getdata())[:10000]

            # Color channel balance
            r_mean, g_mean, b_mean = stat.mean[0], stat.mean[1], stat.mean[2]
            total = r_mean + g_mean + b_mean

            # Dominant channel
            channels = {"red": r_mean, "green": g_mean, "blue": b_mean}
            dominant = max(channels, key=channels.get)

            # Monochrome check
            channel_spread = max(channels.values()) - min(channels.values())
            is_monochrome = channel_spread < 20

            # Warm/Cool balance
            warm = r_mean + g_mean * 0.5
            cool = b_mean + g_mean * 0.5
            warm_cool_ratio = warm / max(cool, 1)

            # Color variety (unique colors in sample)
            unique_colors = len(set(pixels))
            color_richness = min(unique_colors / 10000, 1.0)

            # Palette type
            if is_monochrome:
                palette = "monochrome"
            elif color_richness < 0.1:
                palette = "minimal"
            elif color_richness < 0.3:
                palette = "limited"
            elif warm_cool_ratio > 1.3:
                palette = "warm"
            elif warm_cool_ratio < 0.7:
                palette = "cool"
            else:
                palette = "balanced"

            return {
                "dominant_channel": dominant,
                "channel_balance": {
                    "red": round(r_mean / total * 100, 1) if total else 33,
                    "green": round(g_mean / total * 100, 1) if total else 33,
                    "blue": round(b_mean / total * 100, 1) if total else 33,
                },
                "warm_cool_ratio": round(warm_cool_ratio, 2),
                "temperature": "warm" if warm_cool_ratio > 1.2 else ("cool" if warm_cool_ratio < 0.8 else "neutral"),
                "color_richness": round(color_richness, 2),
                "palette_type": palette,
                "is_monochrome": is_monochrome,
            }
        except Exception as e:
            return {"error": str(e)}

    def assess_quality(self) -> Dict[str, Any]:
        """Assess overall image quality based on multiple factors.

        Returns:
            Dictionary with quality assessment.
        """
        img = self._load_image()
        if img is None:
            return {"error": "Unable to assess"}

        try:
            stat = ImageStat.Stat(img)
            width, height = img.size

            # Resolution score
            megapixels = width * height / 1_000_000
            resolution_score = min(megapixels / 8, 1.0)  # 8MP = perfect

            # Sharpness (based on gradient)
            gray = img.convert("L")
            gray_pixels = list(gray.getdata())
            total_laplacian = 0
            count = 0
            for y in range(1, height - 1):
                for x in range(1, width - 1):
                    idx = y * width + x
                    lap = (
                        gray_pixels[idx - 1] + gray_pixels[idx + 1] +
                        gray_pixels[idx - width] + gray_pixels[idx + width] -
                        4 * gray_pixels[idx]
                    )
                    total_laplacian += abs(lap)
                    count += 1
            sharpness = total_laplacian / max(count, 1)
            sharpness_score = min(sharpness / 50, 1.0)

            # Noise estimation (high frequency content in smooth areas)
            noise_score = 1.0  # Assume good by default

            # Exposure score (brightness in optimal range)
            brightness = sum(stat.mean) / 3
            if 100 <= brightness <= 200:
                exposure_score = 1.0
            elif 80 <= brightness <= 220:
                exposure_score = 0.8
            else:
                exposure_score = 0.5

            # Overall quality
            overall = (resolution_score * 0.3 + sharpness_score * 0.4 + noise_score * 0.1 + exposure_score * 0.2)
            overall = min(max(overall, 0), 1.0)

            return {
                "overall_score": round(overall * 100, 1),
                "grade": (
                    "excellent" if overall >= 0.8
                    else "good" if overall >= 0.6
                    else "fair" if overall >= 0.4
                    else "poor"
                ),
                "resolution_score": round(resolution_score * 100, 1),
                "sharpness_score": round(sharpness_score * 100, 1),
                "exposure_score": round(exposure_score * 100, 1),
                "megapixels": round(megapixels, 2),
            }
        except Exception as e:
            return {"error": str(e)}

    def generate_description(self) -> str:
        """Generate a human-readable description of the image.

        Returns:
            Natural language description string.
        """
        scene = self.classify_scene()
        composition = self.analyze_composition()
        texture = self.analyze_texture()
        harmony = self.analyze_color_harmony()
        quality = self.assess_quality()

        parts = []

        # Scene
        scene_type = scene.get("type", "unknown")
        scene_conf = scene.get("confidence", 0)
        if scene_conf > 0.5:
            scene_map = {
                "outdoor": "outdoor scene",
                "nature": "nature scene",
                "landscape": "landscape",
                "indoor": "indoor scene",
                "night": "night scene",
                "portrait": "portrait-style image",
                "graphic": "graphic design",
                "panorama": "panoramic view",
                "general": "general photograph",
            }
            parts.append(f"This appears to be a {scene_map.get(scene_type, scene_type)}")

        # Composition
        aspect = composition.get("aspect_ratio_label", "")
        if aspect:
            parts.append(f"with {aspect} orientation")
        sym = composition.get("symmetry", "")
        if sym == "high":
            parts.append("and high symmetry")

        # Colors
        temp = harmony.get("temperature", "neutral")
        palette = harmony.get("palette_type", "balanced")
        mono = harmony.get("is_monochrome", False)
        if mono:
            parts.append("featuring a monochrome color palette")
        else:
            parts.append(f"with a {temp} tone and {palette} palette")

        # Texture
        tex = texture.get("classification", "moderate")
        parts.append(f"The image has {tex} texture")

        # Quality
        grade = quality.get("grade", "fair")
        parts.append(f"and overall {grade} quality")

        desc = ". ".join(parts) + "."
        return desc
