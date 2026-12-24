"""Open-Source Repository & License Compliance Checker.

A lightweight CLI utility (Python standard library only) for checking
essential open-source repository files, detecting common open-source
licenses, and evaluating basic license compatibility.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

LICENSE_SIGNATURES: Dict[str, Tuple[str, ...]] = {
    "MIT": (
        "MIT License",
        "Permission is hereby granted, free of charge",
    ),
    "Apache-2.0": (
        "Apache License",
        "Version 2.0, January 2004",
    ),
    "MulanPSL-2.0": (
        "Mulan Permissive Software License",
        "木兰宽松许可证",
    ),
    "GPL-3.0": (
        "GNU GENERAL PUBLIC LICENSE",
        "Version 3, 29 June 2007",
    ),
    "BSD-3-Clause": (
        "Redistribution and use in source and binary forms",
        "Neither the name of",
    ),
}

# Compatibility matrix: (project_license, dependency_license) -> (compatible, note)
COMPATIBILITY_RULES: Dict[Tuple[str, str], Tuple[bool, str]] = {
    ("MIT", "MIT"): (True, "完全兼容：保留原版权声明与 MIT 许可文本即可。"),
    ("MIT", "BSD-3-Clause"): (True, "兼容：需保留原版权声明与免责条款，不得擅用原作者名义背书。"),
    ("MIT", "Apache-2.0"): (True, "兼容：需保留 Apache-2.0 版权声明、NOTICE 文件及修改说明。"),
    ("MIT", "MulanPSL-2.0"): (True, "兼容：双方均为宽松许可证，需保留原版权声明与木兰许可条款。"),
    ("MIT", "GPL-3.0"): (False, "存在传染性冲突：引入 GPL-3.0 依赖并整体分发时，项目整体需以 GPL-3.0 开源。"),
    ("Apache-2.0", "MIT"): (True, "兼容：保留 MIT 版权声明即可安全集成到 Apache-2.0 项目中。"),
    ("Apache-2.0", "Apache-2.0"): (True, "完全兼容：保留原有 LICENSE 与 NOTICE 声明。"),
    ("Apache-2.0", "MulanPSL-2.0"): (True, "兼容：两者均包含明确专利授权，保留各自版权与许可声明即可。"),
    ("Apache-2.0", "GPL-3.0"): (False, "存在传染性冲突：组合分发须满足 GPL-3.0 强著佐权要求。"),
    ("MulanPSL-2.0", "MIT"): (True, "兼容：保留 MIT 版权声明即可。"),
    ("MulanPSL-2.0", "Apache-2.0"): (True, "兼容：需保留 Apache-2.0 的 NOTICE 文件与修改记录。"),
    ("MulanPSL-2.0", "MulanPSL-2.0"): (True, "完全兼容：符合国内社区（如 openKylin）主流开源合规要求。"),
    ("MulanPSL-2.0", "GPL-3.0"): (False, "存在传染性冲突：若静态链接或组合分发，整体须遵循 GPL-3.0。"),
    ("GPL-3.0", "MIT"): (True, "兼容：MIT 可单向兼容并入 GPL-3.0 项目，整体按 GPL-3.0 分发。"),
    ("GPL-3.0", "Apache-2.0"): (True, "兼容：Apache-2.0 与 GPL-3.0 兼容，整体按 GPL-3.0 分发并保留 NOTICE。"),
    ("GPL-3.0", "GPL-3.0"): (True, "完全兼容：保持 GPL-3.0 分发并公开完整源代码。"),
}


def detect_license(license_text: str) -> str:
    """Identify a common SPDX license identifier from license text."""
    normalized = license_text.lower()
    for spdx_id, markers in LICENSE_SIGNATURES.items():
        if any(marker.lower() in normalized for marker in markers):
            return spdx_id
    return "UNKNOWN"


def inspect_repository(repo_path: Path) -> Dict[str, object]:
    """Check whether a repository contains standard open-source health files."""
    if not repo_path.exists() or not repo_path.is_dir():
        raise FileNotFoundError(f"Repository path does not exist: {repo_path}")

    checks = {
        "README.md": (repo_path / "README.md").is_file(),
        "LICENSE": (repo_path / "LICENSE").is_file(),
        ".gitignore": (repo_path / ".gitignore").is_file(),
        "CONTRIBUTING.md": (repo_path / "CONTRIBUTING.md").is_file(),
        "COMPLIANCE.md": (repo_path / "COMPLIANCE.md").is_file(),
    }

    detected_license: Optional[str] = None
    license_file = repo_path / "LICENSE"
    if license_file.is_file():
        detected_license = detect_license(license_file.read_text(encoding="utf-8", errors="ignore"))

    score = sum(1 for present in checks.values() if present)
    return {
        "repository": str(repo_path.resolve()),
        "files": checks,
        "detected_license": detected_license,
        "health_score": f"{score}/{len(checks)}",
        "is_ready_for_open_source": checks["README.md"] and checks["LICENSE"],
    }


def evaluate_compatibility(project_license: str, dependency_license: str) -> Dict[str, object]:
    """Evaluate license compliance when a project depends on a third-party library."""
    key = (project_license, dependency_license)
    if key in COMPATIBILITY_RULES:
        compatible, advice = COMPATIBILITY_RULES[key]
        return {
            "project_license": project_license,
            "dependency_license": dependency_license,
            "compatible": compatible,
            "advice": advice,
        }
    return {
        "project_license": project_license,
        "dependency_license": dependency_license,
        "compatible": None,
        "advice": "未收录该组合规则，请人工核查两份许可证条款或咨询开源法务。",
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="license_checker",
        description="检查开源仓库规范文件并评估常见开源许可证合规性",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    inspect_cmd = subparsers.add_parser("inspect", help="检查本地仓库的 README / LICENSE / 合规文件")
    inspect_cmd.add_argument("path", nargs="?", default=".", help="本地仓库目录路径（默认当前目录）")

    compat_cmd = subparsers.add_parser("compat", help="判断项目许可证与第三方依赖许可证的兼容性")
    compat_cmd.add_argument("--project", required=True, help="本项目许可证（如 MIT / Apache-2.0 / MulanPSL-2.0 / GPL-3.0）")
    compat_cmd.add_argument("--dep", required=True, help="第三方依赖许可证（如 MIT / Apache-2.0 / GPL-3.0）")

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "inspect":
        result = inspect_repository(Path(args.path))
    else:
        result = evaluate_compatibility(args.project, args.dep)

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
