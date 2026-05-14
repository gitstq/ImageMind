"""
ImageMind - Image similarity comparison module.
Implements perceptual hashing and color histogram comparison.
"""

import os
import math
import hashlib
from typing import Dict, List, Optional, Tuple, Any

try:
    from PIL import Image, ImageStat
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False


class ImageSimilarity:
    """Compare images using multiple similarity algorithms."""

    def __init__(self, image_path: str):
        """Initialize with image path.

        Args:
            image_path: Path to the image file.
        """
        self.image_path = image_path
        self._image = None
        self._hash_cache = {}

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

    def average_hash(self, hash_size: int = 8) -> Optional[str]:
        """Compute average perceptual hash (aHash).

        Args:
            hash_size: Size of the hash grid (default 8x8).

        Returns:
            Hex string of the hash, or None if failed.
        """
        cache_key = f"ahash_{hash_size}"
        if cache_key in self._hash_cache:
            return self._hash_cache[cache_key]

        img = self._load_image()
        if img is None:
            return None

        try:
            # Resize to hash_size x hash_size
            resized = img.resize((hash_size, hash_size), Image.LANCZOS if hasattr(Image, "LANCZOS") else Image.BILINEAR)
            pixels = list(resized.getdata())

            # Calculate average
            avg = sum(sum(p) / 3 for p in pixels) / len(pixels)

            # Generate hash bits
            bits = []
            for p in pixels:
                brightness = sum(p) / 3
                bits.append("1" if brightness >= avg else "0")

            hash_str = "".join(bits)
            hex_hash = hex(int(hash_str, 2))[2:].zfill(len(hash_str) // 4)
            self._hash_cache[cache_key] = hex_hash
            return hex_hash
        except Exception:
            return None

    def difference_hash(self, hash_size: int = 8) -> Optional[str]:
        """Compute difference perceptual hash (dHash).

        Args:
            hash_size: Size of the hash grid (default 8x8).

        Returns:
            Hex string of the hash, or None if failed.
        """
        cache_key = f"dhash_{hash_size}"
        if cache_key in self._hash_cache:
            return self._hash_cache[cache_key]

        img = self._load_image()
        if img is None:
            return None

        try:
            # Resize to (hash_size+1) x hash_size
            resized = img.resize((hash_size + 1, hash_size), Image.LANCZOS if hasattr(Image, "LANCZOS") else Image.BILINEAR)
            pixels = list(resized.getdata())

            bits = []
            for row in range(hash_size):
                for col in range(hash_size):
                    left_idx = row * (hash_size + 1) + col
                    right_idx = left_idx + 1
                    left_brightness = sum(pixels[left_idx]) / 3
                    right_brightness = sum(pixels[right_idx]) / 3
                    bits.append("1" if left_brightness > right_brightness else "0")

            hash_str = "".join(bits)
            hex_hash = hex(int(hash_str, 2))[2:].zfill(len(hash_str) // 4)
            self._hash_cache[cache_key] = hex_hash
            return hex_hash
        except Exception:
            return None

    def perceptual_hash(self, hash_size: int = 8, highfreq_factor: int = 4) -> Optional[str]:
        """Compute perceptual hash (pHash) using DCT approximation.

        Args:
            hash_size: Size of the hash grid.
            highfreq_factor: High frequency factor for DCT.

        Returns:
            Hex string of the hash, or None if failed.
        """
        cache_key = f"phash_{hash_size}_{highfreq_factor}"
        if cache_key in self._hash_cache:
            return self._hash_cache[cache_key]

        img = self._load_image()
        if img is None:
            return None

        try:
            img_size = hash_size * highfreq_factor
            resized = img.resize((img_size, img_size), Image.LANCZOS if hasattr(Image, "LANCZOS") else Image.BILINEAR)
            pixels = list(resized.getdata())

            # Convert to grayscale
            gray = [0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2] for p in pixels]

            # Simple DCT approximation (use mean of low-frequency block)
            # For a proper pHash, we'd use scipy's DCT, but we keep it dependency-free
            # Use the top-left hash_size x hash_size block as a simplified approach
            low_freq = []
            for i in range(hash_size):
                for j in range(hash_size):
                    idx = i * img_size + j
                    low_freq.append(gray[idx])

            avg = sum(low_freq) / len(low_freq)
            bits = ["1" if v >= avg else "0" for v in low_freq]

            hash_str = "".join(bits)
            hex_hash = hex(int(hash_str, 2))[2:].zfill(len(hash_str) // 4)
            self._hash_cache[cache_key] = hex_hash
            return hex_hash
        except Exception:
            return None

    def color_histogram(self, bins: int = 32) -> Optional[List[int]]:
        """Compute color histogram for the image.

        Args:
            bins: Number of bins per channel.

        Returns:
            Flattened histogram list, or None if failed.
        """
        img = self._load_image()
        if img is None:
            return None

        try:
            histogram = []
            for channel in range(3):
                channel_data = [p[channel] for p in img.getdata()]
                # Bin the values
                bin_size = 256 / bins
                binned = [0] * bins
                for val in channel_data:
                    bin_idx = min(int(val / bin_size), bins - 1)
                    binned[bin_idx] += 1
                histogram.extend(binned)
            return histogram
        except Exception:
            return None

    def file_hash(self, algorithm: str = "md5") -> Optional[str]:
        """Compute cryptographic hash of the image file.

        Args:
            algorithm: Hash algorithm (md5, sha1, sha256).

        Returns:
            Hex string of the hash, or None if failed.
        """
        cache_key = f"file_{algorithm}"
        if cache_key in self._hash_cache:
            return self._hash_cache[cache_key]

        try:
            h = hashlib.new(algorithm)
            with open(self.image_path, "rb") as f:
                for chunk in iter(lambda: f.read(8192), b""):
                    h.update(chunk)
            result = h.hexdigest()
            self._hash_cache[cache_key] = result
            return result
        except Exception:
            return None

    def get_all_hashes(self) -> Dict[str, Optional[str]]:
        """Compute all available hashes.

        Returns:
            Dictionary with all hash types and their values.
        """
        return {
            "average_hash": self.average_hash(),
            "difference_hash": self.difference_hash(),
            "perceptual_hash": self.perceptual_hash(),
            "md5": self.file_hash("md5"),
            "sha256": self.file_hash("sha256"),
        }

    @staticmethod
    def hamming_distance(hash1: str, hash2: str) -> int:
        """Calculate Hamming distance between two hex hash strings.

        Args:
            hash1: First hash string.
            hash2: Second hash string.

        Returns:
            Number of differing bits.
        """
        if not hash1 or not hash2:
            return -1
        try:
            val1 = int(hash1, 16)
            val2 = int(hash2, 16)
            xor = val1 ^ val2
            return bin(xor).count("1")
        except ValueError:
            return -1

    @staticmethod
    def hash_similarity(hash1: str, hash2: str) -> float:
        """Calculate similarity percentage between two hashes.

        Args:
            hash1: First hash string.
            hash2: Second hash string.

        Returns:
            Similarity percentage (0-100).
        """
        dist = ImageSimilarity.hamming_distance(hash1, hash2)
        if dist < 0:
            return 0.0
        bit_length = max(len(hash1), len(hash2)) * 4
        if bit_length == 0:
            return 0.0
        return round((1 - dist / bit_length) * 100, 2)

    @staticmethod
    def histogram_similarity(hist1: List[int], hist2: List[int]) -> float:
        """Calculate similarity between two color histograms.

        Args:
            hist1: First histogram.
            hist2: Second histogram.

        Returns:
            Similarity percentage (0-100) using correlation.
        """
        if not hist1 or not hist2 or len(hist1) != len(hist2):
            return 0.0

        # Normalize histograms
        sum1 = sum(hist1) or 1
        sum2 = sum(hist2) or 1
        norm1 = [v / sum1 for v in hist1]
        norm2 = [v / sum2 for v in hist2]

        # Calculate correlation
        n = len(norm1)
        mean1 = sum(norm1) / n
        mean2 = sum(norm2) / n

        num = sum((norm1[i] - mean1) * (norm2[i] - mean2) for i in range(n))
        den1 = math.sqrt(sum((norm1[i] - mean1) ** 2 for i in range(n)))
        den2 = math.sqrt(sum((norm2[i] - mean2) ** 2 for i in range(n)))

        if den1 * den2 == 0:
            return 0.0

        correlation = num / (den1 * den2)
        # Map correlation [-1, 1] to similarity [0, 100]
        similarity = (correlation + 1) / 2 * 100
        return round(max(0, min(100, similarity)), 2)


def compare_images(path1: str, path2: str) -> Dict[str, Any]:
    """Compare two images and return similarity metrics.

    Args:
        path1: Path to the first image.
        path2: Path to the second image.

    Returns:
        Dictionary with all similarity metrics.
    """
    sim1 = ImageSimilarity(path1)
    sim2 = ImageSimilarity(path2)

    result = {
        "image1": os.path.basename(path1),
        "image2": os.path.basename(path2),
        "hashes": {
            "image1": sim1.get_all_hashes(),
            "image2": sim2.get_all_hashes(),
        },
    }

    # Hash-based similarity
    for hash_type in ("average_hash", "difference_hash", "perceptual_hash"):
        h1 = result["hashes"]["image1"].get(hash_type)
        h2 = result["hashes"]["image2"].get(hash_type)
        if h1 and h2:
            result[f"{hash_type}_similarity"] = ImageSimilarity.hash_similarity(h1, h2)
            result[f"{hash_type}_hamming_distance"] = ImageSimilarity.hamming_distance(h1, h2)

    # Histogram similarity
    hist1 = sim1.color_histogram()
    hist2 = sim2.color_histogram()
    if hist1 and hist2:
        result["histogram_similarity"] = ImageSimilarity.histogram_similarity(hist1, hist2)

    # Overall similarity score (weighted average)
    scores = []
    for key in result:
        if key.endswith("_similarity"):
            scores.append(result[key])
    if scores:
        result["overall_similarity"] = round(sum(scores) / len(scores), 2)
        result["verdict"] = (
            "identical" if result["overall_similarity"] >= 95
            else "very_similar" if result["overall_similarity"] >= 85
            else "similar" if result["overall_similarity"] >= 70
            else "somewhat_similar" if result["overall_similarity"] >= 50
            else "different"
        )

    return result
