
import glob
import os

import colour
import numpy as np
from colour.hints import ArrayLike, Any

from colour_checker_detection import (
    ROOT_RESOURCES_EXAMPLES,
    detect_colour_checkers_inference,
)

from PIL import Image

IMAGE_DIR = "images"

def main():

    COLOUR_CHECKER_IMAGE_PATHS = glob.glob(
        os.path.join(".", IMAGE_DIR  ,"*.png")
    )

    print(COLOUR_CHECKER_IMAGE_PATHS)

    # 画像の読み込みとデコード（RGBA → RGB変換含む）
    COLOUR_CHECKER_IMAGES = []
    for path in COLOUR_CHECKER_IMAGE_PATHS:
        image = colour.io.read_image(path)
        if image.shape[-1] == 4:
            image = image[:, :, :3]  # アルファチャンネル除去
        decoded_image = colour.cctf_decoding(image)
        COLOUR_CHECKER_IMAGES.append(decoded_image)

    # Debug ---
    #for idx, image in enumerate(COLOUR_CHECKER_IMAGES, start=1):
    #    encoded_image = colour.cctf_encoding(image)
    #    encoded_image = (encoded_image * 255).clip(0, 255).astype("uint8")
    #    pil_image = Image.fromarray(encoded_image)
    #    pil_image.save(f"output_image_{idx}.png")


    SWATCHES = []
    for idx, image in enumerate(COLOUR_CHECKER_IMAGES, start=1):
        for colour_checker_data in detect_colour_checkers_inference(
            image, additional_data=True
        ):
            swatch_colours, swatch_masks, colour_checker_image, quadrilateral = (
                colour_checker_data.values
            )
            SWATCHES.append(swatch_colours)

            # quadrilateral（四隅座標）の表示を追加
            print(f"画像 {idx} のカラーチェッカー四隅座標:")
            print(quadrilateral)

            # Using the additional data to plot the colour checker and masks.
            masks_i = np.zeros(colour_checker_image.shape)
            for mask in swatch_masks:
                masks_i[mask[0] : mask[1], mask[2] : mask[3], ...] = 1

            # マスクを重ねた画像を生成
            image_with_masks = colour.cctf_encoding(np.clip(colour_checker_image + masks_i * 0.25, 0, 1))

            encoded_image = colour.cctf_encoding(image_with_masks)
            encoded_image = (encoded_image * 255).clip(0, 255).astype("uint8")
            pil_image = Image.fromarray(encoded_image)
            pil_image.save(f"output_image_{idx}.png")


if __name__ == "__main__":
    main()
