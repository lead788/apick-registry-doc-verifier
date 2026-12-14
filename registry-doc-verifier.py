#!/usr/bin/env python3
"""등기 발급확인번호 진위 확인 — 제출받은 등기사항증명서의 발급확인번호로 실제 발급 문서인지 일괄 확인합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
