"""
ImageMind - Batch processing module for analyzing multiple images.
"""

import os
import json
import time
from typing import Dict, List, Any, Optional

from .metadata import ImageMetadataExtractor
from .similarity import ImageSimilarity, compare_images
from .analyzer import ContentAnalyzer


class BatchProcessor:
    """Process multiple images in batch with reporting."""

    def __init__(
        self,
        paths: Optional[List[str]] = None,
        directory: Optional[str] = None,
        recursive: bool = False,
        extensions: Optional[List[str]] = None,
    ):
        """Initialize batch processor.

        Args:
            paths: List of image file paths.
            directory: Directory to scan for images.
            recursive: Whether to scan subdirectories.
            extensions: List of file extensions to include.
        """
        self.paths = paths or []
        self.recursive = recursive
        self.extensions = extensions or [
            ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff",
            ".tif", ".webp", ".ico", ".ppm", ".pgm", ".pbm",
        ]
        self.results: List[Dict[str, Any]] = []
        self.errors: List[Dict[str, str]] = []

        if directory:
            self._scan_directory(directory)

    def _scan_directory(self, directory: str) -> None:
        """Scan directory for image files.

        Args:
            directory: Path to directory.
        """
        if not os.path.isdir(directory):
            self.errors.append({"path": directory, "error": "Not a directory"})
            return

        if self.recursive:
            for root, _, files in os.walk(directory):
                for f in sorted(files):
                    ext = os.path.splitext(f)[1].lower()
                    if ext in self.extensions:
                        self.paths.append(os.path.join(root, f))
        else:
            for f in sorted(os.listdir(directory)):
                full_path = os.path.join(directory, f)
                if os.path.isfile(full_path):
                    ext = os.path.splitext(f)[1].lower()
                    if ext in self.extensions:
                        self.paths.append(full_path)

    def analyze_metadata(self, progress_callback=None) -> List[Dict[str, Any]]:
        """Extract metadata from all images.

        Args:
            progress_callback: Optional callback(current, total, path).

        Returns:
            List of metadata dictionaries.
        """
        self.results = []
        total = len(self.paths)

        for i, path in enumerate(self.paths):
            if progress_callback:
                progress_callback(i + 1, total, path)
            try:
                extractor = ImageMetadataExtractor(path)
                data = extractor.extract_all()
                data["source_path"] = path
                self.results.append(data)
            except Exception as e:
                self.errors.append({"path": path, "error": str(e)})

        return self.results

    def analyze_content(self, progress_callback=None) -> List[Dict[str, Any]]:
        """Analyze content of all images.

        Args:
            progress_callback: Optional callback(current, total, path).

        Returns:
            List of analysis dictionaries.
        """
        self.results = []
        total = len(self.paths)

        for i, path in enumerate(self.paths):
            if progress_callback:
                progress_callback(i + 1, total, path)
            try:
                analyzer = ContentAnalyzer(path)
                data = analyzer.analyze()
                data["source_path"] = path
                self.results.append(data)
            except Exception as e:
                self.errors.append({"path": path, "error": str(e)})

        return self.results

    def compute_hashes(self, progress_callback=None) -> List[Dict[str, Any]]:
        """Compute perceptual hashes for all images.

        Args:
            progress_callback: Optional callback(current, total, path).

        Returns:
            List of hash dictionaries.
        """
        self.results = []
        total = len(self.paths)

        for i, path in enumerate(self.paths):
            if progress_callback:
                progress_callback(i + 1, total, path)
            try:
                sim = ImageSimilarity(path)
                data = sim.get_all_hashes()
                data["source_path"] = path
                self.results.append(data)
            except Exception as e:
                self.errors.append({"path": path, "error": str(e)})

        return self.results

    def find_duplicates(self, threshold: float = 90.0) -> List[Dict[str, Any]]:
        """Find duplicate/similar images in the batch.

        Args:
            threshold: Similarity threshold percentage.

        Returns:
            List of duplicate groups.
        """
        # First compute hashes for all
        hash_results = self.compute_hashes()

        duplicates = []
        compared = set()

        for i, item1 in enumerate(hash_results):
            for j, item2 in enumerate(hash_results):
                if i >= j:
                    continue
                pair_key = (i, j)
                if pair_key in compared:
                    continue
                compared.add(pair_key)

                # Compare using average hash
                h1 = item1.get("average_hash")
                h2 = item2.get("average_hash")
                if h1 and h2:
                    similarity = ImageSimilarity.hash_similarity(h1, h2)
                    if similarity >= threshold:
                        duplicates.append({
                            "image1": item1["source_path"],
                            "image2": item2["source_path"],
                            "similarity": similarity,
                            "hash1": h1,
                            "hash2": h2,
                        })

        return sorted(duplicates, key=lambda x: -x["similarity"])

    def generate_report(self, output_format: str = "text") -> str:
        """Generate a summary report of batch processing results.

        Args:
            output_format: Output format ('text' or 'json').

        Returns:
            Report string.
        """
        if output_format == "json":
            return json.dumps({
                "total_images": len(self.paths),
                "successful": len(self.results),
                "errors": len(self.errors),
                "results": self.results,
                "error_details": self.errors,
            }, indent=2, ensure_ascii=False, default=str)

        lines = [
            "=" * 60,
            "  ImageMind - Batch Analysis Report",
            "=" * 60,
            f"  Total images: {len(self.paths)}",
            f"  Successful:   {len(self.results)}",
            f"  Errors:       {len(self.errors)}",
            "-" * 60,
        ]

        for i, result in enumerate(self.results, 1):
            path = result.get("source_path", "Unknown")
            lines.append(f"\n  [{i}] {os.path.basename(path)}")

            if "basic_info" in result:
                info = result["basic_info"]
                if "width" in info:
                    lines.append(f"      Size: {info['width']}x{info['height']} ({info.get('format', '?')})")
                if "megapixels" in info:
                    lines.append(f"      Megapixels: {info['megapixels']}MP")

            if "color_analysis" in result:
                color = result["color_analysis"]
                if "brightness" in color:
                    lines.append(f"      Brightness: {color['brightness'].get('average', '?')} ({color['brightness'].get('classification', '?')})")
                if "dominant_colors" in color:
                    colors = color["dominant_colors"][:3]
                    color_str = " ".join(c["hex"] for c in colors)
                    lines.append(f"      Colors: {color_str}")

            if "quality_score" in result:
                qs = result["quality_score"]
                lines.append(f"      Quality: {qs.get('overall_score', '?')}/100 ({qs.get('grade', '?')})")

            if "description" in result:
                lines.append(f"      {result['description']}")

        if self.errors:
            lines.append(f"\n{'-' * 60}")
            lines.append("  Errors:")
            for err in self.errors:
                lines.append(f"    - {os.path.basename(err['path'])}: {err['error']}")

        lines.append("\n" + "=" * 60)
        return "\n".join(lines)
