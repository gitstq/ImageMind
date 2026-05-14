#!/usr/bin/env python3
"""
ImageMind - Lightweight Local AI Image Intelligence Analysis Engine

A zero-dependency CLI tool for comprehensive image analysis,
similarity comparison, batch processing, and format conversion.
"""

import sys
import os
import argparse
import json

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.metadata import ImageMetadataExtractor
from src.similarity import ImageSimilarity, compare_images
from src.analyzer import ContentAnalyzer
from src.converter import ImageConverter
from src.batch import BatchProcessor
from src.tui import run_interactive, analyze_single, print_banner

__version__ = "1.0.0"


def cmd_analyze(args):
    """Handle 'analyze' command."""
    path = args.image
    if not os.path.isfile(path):
        print(f"Error: File not found: {path}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        extractor = ImageMetadataExtractor(path)
        meta = extractor.extract_all()
        analyzer = ContentAnalyzer(path)
        content = analyzer.analyze()
        result = {"metadata": meta, "content": content}
        print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    else:
        analyze_single(path)


def cmd_metadata(args):
    """Handle 'metadata' command."""
    path = args.image
    if not os.path.isfile(path):
        print(f"Error: File not found: {path}", file=sys.stderr)
        sys.exit(1)

    extractor = ImageMetadataExtractor(path)

    if args.exif_only:
        data = extractor.extract_exif()
    elif args.gps_only:
        data = extractor.extract_gps()
    elif args.colors_only:
        full = extractor.extract_all()
        data = full.get("color_analysis", {})
    else:
        data = extractor.extract_all()

    print(json.dumps(data, indent=2, ensure_ascii=False, default=str))


def cmd_compare(args):
    """Handle 'compare' command."""
    path1, path2 = args.image1, args.image2
    if not os.path.isfile(path1) or not os.path.isfile(path2):
        print("Error: One or both files not found", file=sys.stderr)
        sys.exit(1)

    result = compare_images(path1, path2)
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))


def cmd_hash(args):
    """Handle 'hash' command."""
    path = args.image
    if not os.path.isfile(path):
        print(f"Error: File not found: {path}", file=sys.stderr)
        sys.exit(1)

    sim = ImageSimilarity(path)
    hashes = sim.get_all_hashes()
    print(json.dumps(hashes, indent=2, ensure_ascii=False, default=str))


def cmd_batch(args):
    """Handle 'batch' command."""
    directory = args.directory
    if not os.path.isdir(directory):
        print(f"Error: Directory not found: {directory}", file=sys.stderr)
        sys.exit(1)

    processor = BatchProcessor(
        directory=directory,
        recursive=args.recursive,
    )

    mode = args.mode or "metadata"
    if mode == "metadata":
        processor.analyze_metadata()
    elif mode == "content":
        processor.analyze_content()
    elif mode == "hash":
        processor.compute_hashes()
    elif mode == "duplicates":
        threshold = args.threshold or 85.0
        duplicates = processor.find_duplicates(threshold)
        print(json.dumps(duplicates, indent=2, ensure_ascii=False, default=str))
        return

    fmt = "json" if args.json else "text"
    report = processor.generate_report(fmt)
    print(report)


def cmd_convert(args):
    """Handle 'convert' command."""
    if not os.path.isfile(args.input):
        print(f"Error: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    converter = ImageConverter(args.input)
    result = converter.convert(
        args.output,
        target_format=args.format,
        quality=args.quality,
        optimize=not args.no_optimize,
        max_size=(args.max_width, args.max_height) if args.max_width or args.max_height else None,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))


def cmd_resize(args):
    """Handle 'resize' command."""
    if not os.path.isfile(args.input):
        print(f"Error: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    converter = ImageConverter(args.input)
    result = converter.resize(
        args.output,
        width=args.width,
        height=args.height,
        scale=args.scale,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        prog="imagemind",
        description="🧠 ImageMind - Lightweight Local AI Image Intelligence Analysis Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  imagemind analyze photo.jpg              Full analysis with visual report
  imagemind analyze photo.jpg --json       Full analysis as JSON
  imagemind metadata photo.jpg             Extract all metadata
  imagemind metadata photo.jpg --gps-only  Extract GPS data only
  imagemind compare img1.jpg img2.jpg      Compare two images
  imagemind hash photo.jpg                 Compute perceptual hashes
  imagemind batch ./photos --recursive     Batch analyze directory
  imagemind convert in.png out.webp        Convert format
  imagemind resize in.jpg out.jpg -w 800   Resize image
  imagemind interactive                    Launch interactive TUI
        """,
    )

    parser.add_argument("-v", "--version", action="version", version=f"ImageMind v{__version__}")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # analyze
    p_analyze = subparsers.add_parser("analyze", help="Full image analysis")
    p_analyze.add_argument("image", help="Path to image file")
    p_analyze.add_argument("--json", action="store_true", help="Output as JSON")
    p_analyze.set_defaults(func=cmd_analyze)

    # metadata
    p_meta = subparsers.add_parser("metadata", help="Extract image metadata")
    p_meta.add_argument("image", help="Path to image file")
    p_meta.add_argument("--exif-only", action="store_true", help="EXIF data only")
    p_meta.add_argument("--gps-only", action="store_true", help="GPS data only")
    p_meta.add_argument("--colors-only", action="store_true", help="Color analysis only")
    p_meta.set_defaults(func=cmd_metadata)

    # compare
    p_compare = subparsers.add_parser("compare", help="Compare two images")
    p_compare.add_argument("image1", help="Path to first image")
    p_compare.add_argument("image2", help="Path to second image")
    p_compare.set_defaults(func=cmd_compare)

    # hash
    p_hash = subparsers.add_parser("hash", help="Compute image hashes")
    p_hash.add_argument("image", help="Path to image file")
    p_hash.set_defaults(func=cmd_hash)

    # batch
    p_batch = subparsers.add_parser("batch", help="Batch process directory")
    p_batch.add_argument("directory", help="Directory path")
    p_batch.add_argument("-r", "--recursive", action="store_true", help="Scan recursively")
    p_batch.add_argument("--mode", choices=["metadata", "content", "hash", "duplicates"],
                         help="Analysis mode")
    p_batch.add_argument("--threshold", type=float, default=85.0, help="Duplicate threshold")
    p_batch.add_argument("--json", action="store_true", help="Output as JSON")
    p_batch.set_defaults(func=cmd_batch)

    # convert
    p_convert = subparsers.add_parser("convert", help="Convert image format")
    p_convert.add_argument("input", help="Input image path")
    p_convert.add_argument("output", help="Output image path")
    p_convert.add_argument("-f", "--format", help="Target format (PNG, JPEG, WEBP)")
    p_convert.add_argument("-q", "--quality", type=int, default=85, help="Quality (1-100)")
    p_convert.add_argument("--no-optimize", action="store_true", help="Disable optimization")
    p_convert.add_argument("--max-width", type=int, help="Max width")
    p_convert.add_argument("--max-height", type=int, help="Max height")
    p_convert.set_defaults(func=cmd_convert)

    # resize
    p_resize = subparsers.add_parser("resize", help="Resize image")
    p_resize.add_argument("input", help="Input image path")
    p_resize.add_argument("output", help="Output image path")
    p_resize.add_argument("-w", "--width", type=int, help="Target width")
    p_resize.add_argument("--height", type=int, help="Target height")
    p_resize.add_argument("-s", "--scale", type=float, help="Scale factor")
    p_resize.set_defaults(func=cmd_resize)

    # interactive
    subparsers.add_parser("interactive", help="Launch interactive TUI mode").set_defaults(
        func=lambda args: run_interactive()
    )

    args = parser.parse_args()

    if not args.command:
        print_banner()
        parser.print_help()
        sys.exit(0)

    args.func(args)


if __name__ == "__main__":
    main()
