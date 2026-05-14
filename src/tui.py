"""
ImageMind - Interactive TUI (Terminal User Interface) module.
"""

import os
import sys
import json
from typing import Optional, List

try:
    from PIL import Image
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False

from .metadata import ImageMetadataExtractor
from .similarity import ImageSimilarity, compare_images
from .analyzer import ContentAnalyzer
from .converter import ImageConverter
from .batch import BatchProcessor


# ANSI color codes
class Colors:
    """Terminal color codes."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"


def color_text(text: str, color: str) -> str:
    """Wrap text with ANSI color codes.

    Args:
        text: Text to colorize.
        color: Color code from Colors class.

    Returns:
        Colorized text string.
    """
    return f"{color}{text}{Colors.RESET}"


def bold(text: str) -> str:
    """Make text bold.

    Args:
        text: Text to bold.

    Returns:
        Bold text string.
    """
    return color_text(text, Colors.BOLD)


def print_banner() -> None:
    """Print ImageMind banner."""
    banner = f"""
{color_text('╔══════════════════════════════════════════════════════╗', Colors.CYAN)}
{color_text('║', Colors.CYAN)}  {bold('🧠 ImageMind')} - Lightweight Local AI Image Intelligence  {color_text('║', Colors.CYAN)}
{color_text('║', Colors.CYAN)}  {color_text('   Analysis Engine v1.0.0', Colors.DIM)}                           {color_text('║', Colors.CYAN)}
{color_text('╚══════════════════════════════════════════════════════╝', Colors.CYAN)}
"""
    print(banner)


def print_menu() -> None:
    """Print interactive menu."""
    menu = f"""
{bold('📋 Main Menu')}
  {color_text('1.', Colors.GREEN)} Analyze single image (full report)
  {color_text('2.', Colors.GREEN)} Extract metadata
  {color_text('3.', Colors.GREEN)} Analyze content & quality
  {color_text('4.', Colors.GREEN)} Compare two images
  {color_text('5.', Colors.GREEN)} Batch process directory
  {color_text('6.', Colors.GREEN)} Convert image format
  {color_text('7.', Colors.GREEN)} Resize image
  {color_text('8.', Colors.GREEN)} Find duplicate images
  {color_text('0.', Colors.RED)} Exit
"""
    print(menu)


def get_input(prompt: str) -> str:
    """Get user input with colored prompt.

    Args:
        prompt: Input prompt text.

    Returns:
        User input string.
    """
    return input(f"{color_text('➤ ', Colors.CYAN)}{prompt}: ").strip()


def analyze_single(path: str) -> None:
    """Analyze a single image and display full report.

    Args:
        path: Path to the image file.
    """
    if not os.path.isfile(path):
        print(f"  {color_text('✗', Colors.RED)} File not found: {path}")
        return

    print(f"\n{bold('🔍 Analyzing:')} {os.path.basename(path)}")
    print(f"  {color_text('⏳ Processing...', Colors.YELLOW)}")

    # Metadata
    extractor = ImageMetadataExtractor(path)
    meta = extractor.extract_all()

    # Content analysis
    analyzer = ContentAnalyzer(path)
    content = analyzer.analyze()

    # Display results
    print(f"\n{bold('━━━ 📊 Analysis Report ━━━')}")

    # Basic info
    info = meta.get("basic_info", {})
    if "width" in info:
        print(f"\n  {color_text('📐 Dimensions:', Colors.CYAN)} {info['width']}x{info['height']} ({info.get('format', '?')})")
        print(f"  {color_text('📊 Megapixels:', Colors.CYAN)} {info.get('megapixels', '?')}MP")
        print(f"  {color_text('📐 Aspect Ratio:', Colors.CYAN)} {info.get('aspect_ratio', '?')}")
        print(f"  {color_text('🎨 Color Mode:', Colors.CYAN)} {info.get('mode', '?')}")

    # File info
    finfo = meta.get("file_info", {})
    if "file_size_human" in finfo:
        print(f"\n  {color_text('📁 File Size:', Colors.CYAN)} {finfo['file_size_human']}")
        print(f"  {color_text('📝 Extension:', Colors.CYAN)} {finfo.get('file_extension', '?')}")

    # Color analysis
    color = meta.get("color_analysis", {})
    if "brightness" in color:
        b = color["brightness"]
        print(f"\n  {color_text('☀️  Brightness:', Colors.CYAN)} {b.get('average', '?')} ({b.get('classification', '?')})")
    if "contrast" in color:
        c = color["contrast"]
        print(f"  {color_text('🔲 Contrast:', Colors.CYAN)} {c.get('value', '?')} ({c.get('classification', '?')})")
    if "saturation" in color:
        s = color["saturation"]
        print(f"  {color_text('🎨 Saturation:', Colors.CYAN)} {s.get('average', '?')} ({s.get('classification', '?')})")
    if "color_temperature" in color:
        t = color["color_temperature"]
        print(f"  {color_text('🌡️  Temperature:', Colors.CYAN)} {t.get('estimation', '?')} (ratio: {t.get('ratio', '?')})")
    if "dominant_colors" in color:
        colors = color["dominant_colors"][:5]
        color_blocks = " ".join(
            f"{c['hex']}({c['percentage']}%)" for c in colors
        )
        print(f"  {color_text('🎯 Dominant Colors:', Colors.CYAN)} {color_blocks}")

    # GPS
    gps = meta.get("gps_data", {})
    if "latitude" in gps:
        print(f"\n  {color_text('📍 GPS Location:', Colors.CYAN)} {gps['latitude']:.4f}, {gps['longitude']:.4f}")
        if "google_maps_link" in gps:
            print(f"  {color_text('🗺️  Maps:', Colors.CYAN)} {gps['google_maps_link']}")

    # EXIF
    exif = meta.get("exif_data", {})
    if isinstance(exif, dict) and len(exif) > 1:
        print(f"\n  {color_text('📷 EXIF Data:', Colors.CYAN)}")
        for key, val in list(exif.items())[:8]:
            if key not in ("ExifIFD", "GPSInfo"):
                print(f"    {key}: {val}")

    # Content analysis
    scene = content.get("scene_type", {})
    if scene.get("type") and scene.get("type") != "unknown":
        print(f"\n  {color_text('🖼️  Scene Type:', Colors.CYAN)} {scene['type']} (confidence: {scene.get('confidence', '?')})")

    quality = content.get("quality_score", {})
    if "overall_score" in quality:
        score = quality["overall_score"]
        grade_color = (
            Colors.GREEN if score >= 80
            else Colors.YELLOW if score >= 60
            else Colors.RED
        )
        print(f"  {color_text('⭐ Quality Score:', Colors.CYAN)} {color_text(f'{score}/100', grade_color)} ({quality.get('grade', '?')})")

    # Description
    desc = content.get("description", "")
    if desc:
        print(f"\n  {color_text('📝 Description:', Colors.CYAN)} {desc}")

    print()


def compare_two(path1: str, path2: str) -> None:
    """Compare two images and display results.

    Args:
        path1: Path to first image.
        path2: Path to second image.
    """
    if not os.path.isfile(path1) or not os.path.isfile(path2):
        print(f"  {color_text('✗', Colors.RED)} One or both files not found")
        return

    print(f"\n{bold('🔍 Comparing:')} {os.path.basename(path1)} vs {os.path.basename(path2)}")
    print(f"  {color_text('⏳ Analyzing...', Colors.YELLOW)}")

    result = compare_images(path1, path2)

    print(f"\n{bold('━━━ 📊 Comparison Report ━━━')}")

    for key, val in result.items():
        if key in ("image1", "image2", "hashes"):
            continue
        if isinstance(val, (int, float)):
            color = Colors.GREEN if val >= 80 else (Colors.YELLOW if val >= 50 else Colors.RED)
            print(f"  {color_text(f'{key}:', Colors.CYAN)} {color_text(str(val), color)}")
        elif isinstance(val, str):
            print(f"  {color_text(f'{key}:', Colors.CYAN)} {val}")

    print()


def batch_process(directory: str, recursive: bool = False) -> None:
    """Batch process images in a directory.

    Args:
        directory: Directory path.
        recursive: Whether to scan recursively.
    """
    if not os.path.isdir(directory):
        print(f"  {color_text('✗', Colors.RED)} Directory not found: {directory}")
        return

    print(f"\n{bold('📂 Scanning:')} {directory} {'(recursive)' if recursive else ''}")

    processor = BatchProcessor(directory=directory, recursive=recursive)
    print(f"  Found {color_text(str(len(processor.paths)), Colors.GREEN)} images")

    if not processor.paths:
        return

    def progress(current, total, path):
        pct = current / total * 100
        bar_len = 30
        filled = int(bar_len * current / total)
        bar = "█" * filled + "░" * (bar_len - filled)
        sys.stdout.write(
            f"\r  [{color_text(bar, Colors.GREEN)}] {pct:.0f}% "
            f"({current}/{total}) {os.path.basename(path)[:30]}"
        )
        sys.stdout.flush()

    print(f"\n  {color_text('⏳ Analyzing...', Colors.YELLOW)}")
    processor.analyze_metadata(progress_callback=progress)
    print()

    report = processor.generate_report("text")
    print(report)


def convert_image(input_path: str, output_path: str, quality: int = 85) -> None:
    """Convert image format.

    Args:
        input_path: Input image path.
        output_path: Output image path.
        quality: Quality for lossy formats.
    """
    converter = ImageConverter(input_path)
    result = converter.convert(output_path, quality=quality)

    if result.get("success"):
        print(f"\n  {color_text('✓', Colors.GREEN)} Conversion successful!")
        print(f"  {color_text('Input:', Colors.CYAN)} {result['input_size']} bytes")
        print(f"  {color_text('Output:', Colors.CYAN)} {result['output_size']} bytes")
        savings = result.get('size_savings_percent', 0)
        color = Colors.GREEN if savings > 0 else Colors.YELLOW
        print(f"  {color_text('Savings:', Colors.CYAN)} {color_text(f'{savings}%', color)}")
    else:
        print(f"\n  {color_text('✗', Colors.RED)} Conversion failed: {result.get('error', 'Unknown')}")


def find_duplicates(directory: str, threshold: float = 85.0) -> None:
    """Find duplicate images in directory.

    Args:
        directory: Directory to scan.
        threshold: Similarity threshold.
    """
    processor = BatchProcessor(directory=directory)
    print(f"\n  Found {len(processor.paths)} images, computing hashes...")

    duplicates = processor.find_duplicates(threshold=threshold)

    if not duplicates:
        print(f"\n  {color_text('✓', Colors.GREEN)} No duplicates found (threshold: {threshold}%)")
    else:
        print(f"\n  {color_text(f'Found {len(duplicates)} similar pairs:', Colors.YELLOW)}")
        for dup in duplicates[:20]:
            img1_name = os.path.basename(dup['image1'])
            img2_name = os.path.basename(dup['image2'])
            sim_pct = f"{dup['similarity']}%"
            sim_text = color_text(sim_pct, Colors.CYAN)
            print(f"    {sim_text} {img1_name} <-> {img2_name}")
        if len(duplicates) > 20:
            print(f"    ... and {len(duplicates) - 20} more")


def run_interactive() -> None:
    """Run interactive TUI mode."""
    print_banner()

    while True:
        print_menu()
        choice = get_input("Select option")

        if choice == "0":
            print(f"\n  {color_text('👋 Goodbye!', Colors.CYAN)}\n")
            break
        elif choice == "1":
            path = get_input("Image path")
            analyze_single(path)
        elif choice == "2":
            path = get_input("Image path")
            if os.path.isfile(path):
                extractor = ImageMetadataExtractor(path)
                data = extractor.extract_all()
                print(json.dumps(data, indent=2, ensure_ascii=False, default=str))
        elif choice == "3":
            path = get_input("Image path")
            if os.path.isfile(path):
                analyzer = ContentAnalyzer(path)
                data = analyzer.analyze()
                print(json.dumps(data, indent=2, ensure_ascii=False, default=str))
        elif choice == "4":
            p1 = get_input("First image path")
            p2 = get_input("Second image path")
            compare_two(p1, p2)
        elif choice == "5":
            d = get_input("Directory path")
            r = get_input("Recursive? (y/n)").lower() == "y"
            batch_process(d, r)
        elif choice == "6":
            inp = get_input("Input image path")
            out = get_input("Output path (e.g., output.webp)")
            convert_image(inp, out)
        elif choice == "7":
            inp = get_input("Image path")
            out = get_input("Output path")
            w = get_input("Width (leave empty for auto)")
            h = get_input("Height (leave empty for auto)")
            converter = ImageConverter(inp)
            result = converter.resize(
                out,
                width=int(w) if w else None,
                height=int(h) if h else None,
            )
            if result.get("success"):
                print(f"  {color_text('✓', Colors.GREEN)} {result['original_size']} -> {result['new_size']}")
        elif choice == "8":
            d = get_input("Directory path")
            t = get_input("Threshold (default 85)")
            threshold = float(t) if t else 85.0
            find_duplicates(d, threshold)
        else:
            print(f"  {color_text('Invalid option', Colors.RED)}")

        input(f"\n  {color_text('Press Enter to continue...', Colors.DIM)}")
