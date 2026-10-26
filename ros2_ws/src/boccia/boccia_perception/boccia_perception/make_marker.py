"""キャリブレーション用の AR マーカーを、印刷用の PDF (A4) にする.

  ros2 run boccia_perception make_marker --config <calibration_marker.yaml> --out markers.pdf

calibration_marker.yaml のマーカー 1 枚につき A4 を 1 ページ作る. 黒い四角の一辺が size になるように
大きさを合わせてあるので、印刷するときは「実際のサイズ」「100%」を選ぶ (「用紙に合わせる」にしない).
印刷したら定規で一辺を測り、ずれていたら size を実測値に書き換える.
"""

import argparse

import cv2
import numpy as np
from PIL import Image

from boccia_perception.calibration import load_marker_config, make_marker_image

DPI = 300
A4_MM = (210, 297)


def mm_to_px(mm: float) -> int:
    return int(round(mm / 25.4 * DPI))


def marker_page(dictionary: str, marker_id: int, size_m: float, x: float, y: float) -> np.ndarray:
    page = np.full((mm_to_px(A4_MM[1]), mm_to_px(A4_MM[0])), 255, np.uint8)
    marker_px = mm_to_px(size_m * 1000)
    margin_px = marker_px // 4      # まわりの白い余白 (無いと見つけにくい)
    image = make_marker_image(dictionary, marker_id, marker_px, margin_px)
    top = (page.shape[0] - image.shape[0]) // 2
    left = (page.shape[1] - image.shape[1]) // 2
    page[top:top + image.shape[0], left:left + image.shape[1]] = image
    # 枠 (切り取り線) と、マーカーの +x を示す矢印 (yaw = 0 なら、矢印を base_link の +x = ロボットの正面に向けて置く)
    cv2.rectangle(page, (left, top), (left + image.shape[1], top + image.shape[0]), 160, 2)
    right, cy = left + image.shape[1], page.shape[0] // 2
    cv2.arrowedLine(page, (right + mm_to_px(5), cy), (right + mm_to_px(35), cy), 0, 6, tipLength=0.3)
    cv2.putText(page, '+x', (right + mm_to_px(12), cy - mm_to_px(5)),
                cv2.FONT_HERSHEY_SIMPLEX, 2.0, 0, 4, cv2.LINE_AA)
    lines = [f'{dictionary}  id {marker_id}   size {size_m * 100:.1f} cm',
             f'center: x = {x:.3f} m, y = {y:.3f} m (base_link)',
             'yaw = 0: point the arrow (+x) to the robot front (+x of base_link)',
             'Print at 100% (actual size). Measure the black square after printing.']
    for i, text in enumerate(lines):
        cv2.putText(page, text, (mm_to_px(15), top + image.shape[0] + mm_to_px(15 + 10 * i)),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.6, 0, 3, cv2.LINE_AA)
    return page


def main():
    parser = argparse.ArgumentParser(description='キャリブレーション用の AR マーカーを印刷用 PDF にする')
    parser.add_argument('--config', required=True, help='calibration_marker.yaml のパス')
    parser.add_argument('--out', default='calibration_markers.pdf', help='書き出す PDF のパス')
    args = parser.parse_args()
    dictionary, size, markers = load_marker_config(args.config)
    pages = [Image.fromarray(marker_page(dictionary, i, size, pose[0, 3], pose[1, 3]))
             for i, pose in sorted(markers.items())]
    pages[0].save(args.out, save_all=True, append_images=pages[1:], resolution=DPI)
    print(f'{args.out} に {len(pages)} ページ書き出しました (A4, 100% で印刷すること)')


if __name__ == '__main__':
    main()
