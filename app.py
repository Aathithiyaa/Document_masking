from __future__ import annotations

import argparse
from pathlib import Path

from src.extraction import extract_text
from src.masking.hmac_masking import mask_text
from src.pii_detection.presidio_detector import detect_pii
from src.reporting.report_generator import generate_report
from src.utils.logger import get_logger


logger = get_logger(__name__)


def process_document(input_path: Path, output_path: Path | None = None) -> Path:
    text = extract_text(input_path)
    detections = detect_pii(text)
    masked_text, _mask_map = mask_text(text, detections)
    report = generate_report(masked_text)

    if output_path is None:
        output_path = Path("output_docs") / f"{input_path.stem}_masked_report.txt"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")
    logger.info("Masked report written to %s", output_path)
    return output_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Secure local banking document masker and report generator."
    )
    parser.add_argument("input", type=Path, help="Path to a PDF, DOCX, XLSX, XLS, CSV, or TXT file.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Optional output report path. Defaults to output_docs/<name>_masked_report.txt.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    output_path = process_document(args.input, args.output)
    print(f"Secure masked report created: {output_path}")


if __name__ == "__main__":
    main()
