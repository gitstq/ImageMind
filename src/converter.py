"""
ImageMind - Image format conversion and optimization module.
"""

import os
from typing import Dict, Any, Optional, Tuple

try:
    from PIL import Image
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False


class ImageConverter:
    """Convert and optimize images between formats."""

    SUPPORTED_FORMATS = {
        ".jpg": "JPEG",
        ".jpeg": "JPEG",
        ".png": "PNG",
        ".gif": "GIF",
        ".bmp": "BMP",
        ".tiff": "TIFF",
        ".tif": "TIFF",
        ".webp": "WEBP",
        ".ico": "ICO",
        ".ppm": "PPM",
    }

    FORMAT_EXTENSIONS = {v: k for k, v in SUPPORTED_FORMATS.items()}

    def __init__(self, image_path: str):
        """Initialize converter with image path.

        Args:
            image_path: Path to the source image.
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
                self._image = Image.open(self.image_path)
            except Exception:
                return None
        return self._image

    def convert(
        self,
        output_path: str,
        target_format: Optional[str] = None,
        quality: int = 85,
        optimize: bool = True,
        max_size: Optional[Tuple[int, int]] = None,
        background: str = "white",
    ) -> Dict[str, Any]:
        """Convert image to target format.

        Args:
            output_path: Output file path.
            target_format: Target format (e.g., 'PNG', 'JPEG'). Auto-detected from extension if None.
            quality: Quality for lossy formats (1-100).
            optimize: Whether to optimize the output.
            max_size: Maximum dimensions (width, height). Maintains aspect ratio.
            background: Background color for formats without transparency.

        Returns:
            Dictionary with conversion result.
        """
        img = self._load_image()
        if img is None:
            return {"success": False, "error": "Unable to load image (Pillow required)"}

        try:
            # Determine target format
            if target_format is None:
                ext = os.path.splitext(output_path)[1].lower()
                target_format = self.SUPPORTED_FORMATS.get(ext, "PNG")

            # Resize if max_size specified
            if max_size:
                img = self._resize_with_aspect_ratio(img, max_size)

            # Handle transparency for JPEG
            if target_format.upper() == "JPEG":
                if img.mode in ("RGBA", "LA", "PA", "P"):
                    bg = Image.new("RGB", img.size, background)
                    if img.mode == "P":
                        img = img.convert("RGBA")
                    bg.paste(img, mask=img.split()[-1] if "A" in img.mode else None)
                    img = bg
                elif img.mode != "RGB":
                    img = img.convert("RGB")

            # Save options
            save_kwargs = {"optimize": optimize}
            if target_format.upper() == "JPEG":
                save_kwargs["quality"] = quality
                save_kwargs["progressive"] = True
            elif target_format.upper() == "PNG":
                save_kwargs["compress_level"] = max(1, 9 - quality // 12)
            elif target_format.upper() == "WEBP":
                save_kwargs["quality"] = quality

            # Ensure output directory exists
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

            img.save(output_path, format=target_format, **save_kwargs)

            # Get output file info
            output_size = os.path.getsize(output_path)
            input_size = os.path.getsize(self.image_path)
            savings = round((1 - output_size / max(input_size, 1)) * 100, 1)

            return {
                "success": True,
                "input_path": self.image_path,
                "output_path": output_path,
                "input_size": input_size,
                "output_size": output_size,
                "size_savings_percent": savings,
                "format": target_format,
                "dimensions": f"{img.width}x{img.height}",
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def resize(
        self,
        output_path: str,
        width: Optional[int] = None,
        height: Optional[int] = None,
        scale: Optional[float] = None,
        maintain_aspect: bool = True,
    ) -> Dict[str, Any]:
        """Resize image.

        Args:
            output_path: Output file path.
            width: Target width in pixels.
            height: Target height in pixels.
            scale: Scale factor (e.g., 0.5 for half size).
            maintain_aspect: Whether to maintain aspect ratio.

        Returns:
            Dictionary with resize result.
        """
        img = self._load_image()
        if img is None:
            return {"success": False, "error": "Unable to load image"}

        try:
            orig_w, orig_h = img.size

            if scale:
                new_w = int(orig_w * scale)
                new_h = int(orig_h * scale)
            elif width and height and not maintain_aspect:
                new_w, new_h = width, height
            elif width:
                ratio = width / orig_w
                new_w = width
                new_h = int(orig_h * ratio) if maintain_aspect else height or orig_h
            elif height:
                ratio = height / orig_h
                new_h = height
                new_w = int(orig_w * ratio) if maintain_aspect else width or orig_w
            else:
                return {"success": False, "error": "Must specify width, height, or scale"}

            resized = img.resize((new_w, new_h), Image.LANCZOS if hasattr(Image, "LANCZOS") else Image.BILINEAR)

            # Handle format conversion (e.g., RGBA -> JPEG)
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            ext = os.path.splitext(output_path)[1].lower()
            fmt = self.SUPPORTED_FORMATS.get(ext, None)

            save_img = resized
            if fmt == "JPEG" and resized.mode in ("RGBA", "LA", "PA", "P"):
                bg = Image.new("RGB", resized.size, "white")
                if resized.mode == "P":
                    resized_rgba = resized.convert("RGBA")
                    bg.paste(resized_rgba, mask=resized_rgba.split()[-1])
                else:
                    bg.paste(resized, mask=resized.split()[-1] if "A" in resized.mode else None)
                save_img = bg
            elif fmt == "JPEG" and resized.mode != "RGB":
                save_img = resized.convert("RGB")

            save_img.save(output_path, format=fmt)

            return {
                "success": True,
                "original_size": f"{orig_w}x{orig_h}",
                "new_size": f"{new_w}x{new_h}",
                "output_path": output_path,
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def optimize(self, output_path: str, quality: int = 80) -> Dict[str, Any]:
        """Optimize image file size.

        Args:
            output_path: Output file path.
            quality: Target quality (1-100).

        Returns:
            Dictionary with optimization result.
        """
        return self.convert(output_path, quality=quality, optimize=True)

    @staticmethod
    def _resize_with_aspect_ratio(img: Any, max_size: Tuple[int, int]) -> Any:
        """Resize image maintaining aspect ratio within max bounds.

        Args:
            img: PIL Image.
            max_size: Maximum (width, height).

        Returns:
            Resized PIL Image.
        """
        max_w, max_h = max_size
        orig_w, orig_h = img.size

        ratio = min(max_w / orig_w, max_h / orig_h, 1.0)
        if ratio >= 1.0:
            return img

        new_w = int(orig_w * ratio)
        new_h = int(orig_h * ratio)
        return img.resize((new_w, new_h), Image.LANCZOS if hasattr(Image, "LANCZOS") else Image.BILINEAR)
