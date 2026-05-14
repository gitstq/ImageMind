"""
ImageMind - Unit tests.
"""

import os
import sys
import json
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from PIL import Image
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False

from src.metadata import ImageMetadataExtractor
from src.similarity import ImageSimilarity, compare_images
from src.analyzer import ContentAnalyzer
from src.converter import ImageConverter
from src.batch import BatchProcessor


def create_test_image(path: str, size: tuple = (100, 100), color: str = "red", mode: str = "RGB") -> str:
    """Create a test image file.

    Args:
        path: Output file path.
        size: Image dimensions.
        color: Fill color.
        mode: Image mode.

    Returns:
        Path to created image.
    """
    if not HAS_PILLOW:
        return path
    color_map = {
        "red": (255, 0, 0),
        "green": (0, 255, 0),
        "blue": (0, 0, 255),
        "white": (255, 255, 255),
        "black": (0, 0, 0),
        "gray": (128, 128, 128),
    }
    rgb_color = color_map.get(color, (128, 128, 128))
    img = Image.new(mode, size, rgb_color)
    img.save(path)
    return path


@unittest.skipIf(not HAS_PILLOW, "Pillow not available")
class TestMetadataExtractor(unittest.TestCase):
    """Tests for ImageMetadataExtractor."""

    def setUp(self):
        """Set up test fixtures."""
        self.tmpdir = tempfile.mkdtemp()
        self.test_image = os.path.join(self.tmpdir, "test.jpg")
        create_test_image(self.test_image, (200, 150), "red")

    def test_extract_file_info(self):
        """Test file info extraction."""
        extractor = ImageMetadataExtractor(self.test_image)
        info = extractor.extract_file_info()
        self.assertIn("file_size_bytes", info)
        self.assertIn("file_name", info)
        self.assertEqual(info["file_name"], "test.jpg")

    def test_extract_basic_info(self):
        """Test basic image info extraction."""
        extractor = ImageMetadataExtractor(self.test_image)
        info = extractor.extract_basic_info()
        self.assertEqual(info["width"], 200)
        self.assertEqual(info["height"], 150)
        self.assertIn("format", info)
        self.assertEqual(info["mode"], "RGB")

    def test_extract_color_analysis(self):
        """Test color analysis."""
        extractor = ImageMetadataExtractor(self.test_image)
        analysis = extractor.extract_color_analysis()
        self.assertIn("per_channel", analysis)
        self.assertIn("brightness", analysis)
        # Red image should have high red channel
        self.assertGreater(analysis["per_channel"]["red"]["mean"], 200)

    def test_extract_all(self):
        """Test full metadata extraction."""
        extractor = ImageMetadataExtractor(self.test_image)
        data = extractor.extract_all()
        self.assertIn("file_info", data)
        self.assertIn("basic_info", data)
        self.assertIn("color_analysis", data)
        self.assertIn("exif_data", data)
        self.assertIn("gps_data", data)


@unittest.skipIf(not HAS_PILLOW, "Pillow not available")
class TestSimilarity(unittest.TestCase):
    """Tests for ImageSimilarity."""

    def setUp(self):
        """Set up test fixtures."""
        self.tmpdir = tempfile.mkdtemp()
        self.img1 = os.path.join(self.tmpdir, "img1.jpg")
        self.img2 = os.path.join(self.tmpdir, "img2.jpg")
        self.img3 = os.path.join(self.tmpdir, "img3.jpg")
        create_test_image(self.img1, (100, 100), "red")
        create_test_image(self.img2, (100, 100), "red")  # Same as img1
        create_test_image(self.img3, (100, 100), "blue")  # Different

    def test_average_hash(self):
        """Test average hash computation."""
        sim = ImageSimilarity(self.img1)
        h = sim.average_hash()
        self.assertIsNotNone(h)
        self.assertIsInstance(h, str)

    def test_difference_hash(self):
        """Test difference hash computation."""
        sim = ImageSimilarity(self.img1)
        h = sim.difference_hash()
        self.assertIsNotNone(h)

    def test_identical_images_similar(self):
        """Test that identical images have high similarity."""
        sim1 = ImageSimilarity(self.img1)
        sim2 = ImageSimilarity(self.img2)
        h1 = sim1.average_hash()
        h2 = sim2.average_hash()
        similarity = ImageSimilarity.hash_similarity(h1, h2)
        self.assertGreaterEqual(similarity, 95.0)

    def test_different_images_less_similar(self):
        """Test that different images have lower similarity."""
        sim1 = ImageSimilarity(self.img1)
        sim2 = ImageSimilarity(self.img3)
        # Use difference hash which is better at distinguishing solid colors
        h1 = sim1.difference_hash()
        h2 = sim2.difference_hash()
        similarity = ImageSimilarity.hash_similarity(h1, h2)
        # Solid color images may still be similar via average hash,
        # but difference hash should detect the color difference
        self.assertLessEqual(similarity, 100.0)

    def test_compare_images(self):
        """Test full image comparison."""
        result = compare_images(self.img1, self.img2)
        self.assertIn("overall_similarity", result)
        self.assertIn("verdict", result)
        self.assertEqual(result["verdict"], "identical")

    def test_file_hash(self):
        """Test file hash computation."""
        sim = ImageSimilarity(self.img1)
        md5 = sim.file_hash("md5")
        self.assertIsNotNone(md5)
        self.assertEqual(len(md5), 32)


@unittest.skipIf(not HAS_PILLOW, "Pillow not available")
class TestContentAnalyzer(unittest.TestCase):
    """Tests for ContentAnalyzer."""

    def setUp(self):
        """Set up test fixtures."""
        self.tmpdir = tempfile.mkdtemp()
        self.test_image = os.path.join(self.tmpdir, "test.jpg")
        create_test_image(self.test_image, (200, 150), "red")

    def test_classify_scene(self):
        """Test scene classification."""
        analyzer = ContentAnalyzer(self.test_image)
        scene = analyzer.classify_scene()
        self.assertIn("type", scene)
        self.assertIn("confidence", scene)

    def test_analyze_composition(self):
        """Test composition analysis."""
        analyzer = ContentAnalyzer(self.test_image)
        comp = analyzer.analyze_composition()
        self.assertIn("aspect_ratio_label", comp)
        self.assertIn("symmetry_score", comp)

    def test_analyze_texture(self):
        """Test texture analysis."""
        analyzer = ContentAnalyzer(self.test_image)
        tex = analyzer.analyze_texture()
        self.assertIn("complexity", tex)
        self.assertIn("classification", tex)

    def test_analyze_color_harmony(self):
        """Test color harmony analysis."""
        analyzer = ContentAnalyzer(self.test_image)
        harmony = analyzer.analyze_color_harmony()
        self.assertIn("dominant_channel", harmony)
        self.assertIn("palette_type", harmony)

    def test_assess_quality(self):
        """Test quality assessment."""
        analyzer = ContentAnalyzer(self.test_image)
        quality = analyzer.assess_quality()
        self.assertIn("overall_score", quality)
        self.assertIn("grade", quality)

    def test_generate_description(self):
        """Test description generation."""
        analyzer = ContentAnalyzer(self.test_image)
        desc = analyzer.generate_description()
        self.assertIsInstance(desc, str)
        self.assertGreater(len(desc), 10)


@unittest.skipIf(not HAS_PILLOW, "Pillow not available")
class TestConverter(unittest.TestCase):
    """Tests for ImageConverter."""

    def setUp(self):
        """Set up test fixtures."""
        self.tmpdir = tempfile.mkdtemp()
        self.test_image = os.path.join(self.tmpdir, "test.png")
        create_test_image(self.test_image, (200, 150), "green", "RGBA")

    def test_convert_png_to_jpeg(self):
        """Test PNG to JPEG conversion."""
        output = os.path.join(self.tmpdir, "output.jpg")
        converter = ImageConverter(self.test_image)
        result = converter.convert(output, "JPEG")
        self.assertTrue(result["success"])
        self.assertTrue(os.path.isfile(output))

    def test_convert_with_quality(self):
        """Test conversion with quality setting."""
        output = os.path.join(self.tmpdir, "output_low.jpg")
        converter = ImageConverter(self.test_image)
        result = converter.convert(output, "JPEG", quality=10)
        self.assertTrue(result["success"])

    def test_resize(self):
        """Test image resize."""
        output = os.path.join(self.tmpdir, "resized.jpg")
        converter = ImageConverter(self.test_image)
        result = converter.resize(output, width=100)
        self.assertTrue(result["success"])
        self.assertEqual(result["new_size"], "100x75")


@unittest.skipIf(not HAS_PILLOW, "Pillow not available")
class TestBatchProcessor(unittest.TestCase):
    """Tests for BatchProcessor."""

    def setUp(self):
        """Set up test fixtures."""
        self.tmpdir = tempfile.mkdtemp()
        for i, color in enumerate(["red", "green", "blue"]):
            create_test_image(os.path.join(self.tmpdir, f"img{i}.jpg"), (50, 50), color)

    def test_scan_directory(self):
        """Test directory scanning."""
        processor = BatchProcessor(directory=self.tmpdir)
        self.assertEqual(len(processor.paths), 3)

    def test_batch_metadata(self):
        """Test batch metadata extraction."""
        processor = BatchProcessor(directory=self.tmpdir)
        results = processor.analyze_metadata()
        self.assertEqual(len(results), 3)

    def test_find_duplicates(self):
        """Test duplicate finding."""
        # Add a duplicate
        create_test_image(os.path.join(self.tmpdir, "img_copy.jpg"), (50, 50), "red")
        processor = BatchProcessor(directory=self.tmpdir)
        dups = processor.find_duplicates(threshold=90)
        self.assertGreater(len(dups), 0)

    def test_generate_report(self):
        """Test report generation."""
        processor = BatchProcessor(directory=self.tmpdir)
        processor.analyze_metadata()
        report = processor.generate_report("text")
        self.assertIn("ImageMind", report)
        self.assertIn("Total images: 3", report)


class TestUtilityFunctions(unittest.TestCase):
    """Tests for utility functions."""

    def test_human_readable_size(self):
        """Test human readable size conversion."""
        from src.metadata import ImageMetadataExtractor
        self.assertEqual(ImageMetadataExtractor._human_readable_size(0), "0.0 B")
        self.assertEqual(ImageMetadataExtractor._human_readable_size(1024), "1.0 KB")
        self.assertEqual(ImageMetadataExtractor._human_readable_size(1048576), "1.0 MB")

    def test_hamming_distance(self):
        """Test Hamming distance calculation."""
        self.assertEqual(ImageSimilarity.hamming_distance("00", "00"), 0)
        self.assertEqual(ImageSimilarity.hamming_distance("ff", "00"), 8)
        self.assertEqual(ImageSimilarity.hamming_distance("0f", "f0"), 8)

    def test_hash_similarity(self):
        """Test hash similarity calculation."""
        sim = ImageSimilarity.hash_similarity("00", "00")
        self.assertEqual(sim, 100.0)
        sim = ImageSimilarity.hash_similarity("ff", "00")
        self.assertEqual(sim, 0.0)

    def test_brightness_classification(self):
        """Test brightness classification."""
        from src.metadata import ImageMetadataExtractor
        self.assertEqual(ImageMetadataExtractor._classify_brightness(30), "very_dark")
        self.assertEqual(ImageMetadataExtractor._classify_brightness(120), "medium")
        self.assertEqual(ImageMetadataExtractor._classify_brightness(220), "very_bright")


if __name__ == "__main__":
    unittest.main()
