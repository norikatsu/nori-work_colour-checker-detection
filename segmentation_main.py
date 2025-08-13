
import glob
import os

import colour
import numpy as np
from colour.hints import ArrayLike, Any

from colour_checker_detection import (
    ROOT_RESOURCES_EXAMPLES,
    detect_colour_checkers_segmentation,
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



    SWATCHES = []
    for idx, image in enumerate(COLOUR_CHECKER_IMAGES, start=1):
        for colour_checker_data in detect_colour_checkers_segmentation(
            #image, additional_data=True ,show=True
            image, additional_data=True 
        ):

            #print(colour_checker_data.values)
            print( "len = " , len(colour_checker_data.values))

            # 各色情報,     各色領域の座標 , チャート画像      ,チャート領域座標
            swatch_colours, swatch_masks, colour_checker_image, quadrilateral = colour_checker_data.values
            print(swatch_masks)
            
            SWATCHES.append(swatch_colours)


            # Using the additional data to plot the colour checker and masks.
            masks_i = np.zeros(colour_checker_image.shape)
            for mask in swatch_masks:
                masks_i[mask[0] : mask[1], mask[2] : mask[3], ...] = 1


                D65 = colour.CCS_ILLUMINANTS["CIE 1931 2 Degree Standard Observer"]["D65"]
                REFERENCE_COLOUR_CHECKER = colour.CCS_COLOURCHECKERS[
                    "ColorChecker24 - After November 2014"
                ]

                colour_checker_rows = REFERENCE_COLOUR_CHECKER.rows
                colour_checker_columns = REFERENCE_COLOUR_CHECKER.columns

                # NOTE The reference swatches values as produced by the "colour.XYZ_to_RGB"
                # definition are linear by default.
                # See https://github.com/colour-science/colour-checker-detection/discussions/59
                # for more information.
                REFERENCE_SWATCHES = colour.XYZ_to_RGB(
                    colour.xyY_to_XYZ(list(REFERENCE_COLOUR_CHECKER.data.values())),
                    "sRGB",
                    REFERENCE_COLOUR_CHECKER.illuminant,
                )

                for i, swatches in enumerate(SWATCHES):
                    swatches_xyY = colour.XYZ_to_xyY(colour.RGB_to_XYZ(swatches, "sRGB", D65))

                    # 読み込んだ画像のカラーチェッカーデータ を元に チェッカーデータを作成 
                    colour_checker = colour.characterisation.ColourChecker(
                        os.path.basename(COLOUR_CHECKER_IMAGE_PATHS[i]),
                        dict(zip(REFERENCE_COLOUR_CHECKER.data.keys(), swatches_xyY, strict=False)),
                        D65,
                        colour_checker_rows,
                        colour_checker_columns,
                    )

                    ##colour.plotting.plot_multi_colour_checkers(
                    ##    [REFERENCE_COLOUR_CHECKER, colour_checker]
                    ##)

                    ## # カラーチェッカー比較画像をPNGとして保存
                    ## fig, axes = colour.plotting.plot_multi_colour_checkers(
                    ##     [REFERENCE_COLOUR_CHECKER, colour_checker],
                    ##     standalone=False,
                    ##     return_figure=True
                    ## )
                    ## fig.savefig(f"colour_checker_comparison_{i+1}.png", bbox_inches="tight")
                    ## fig.clf()


                    ##swatches_f = colour.colour_correction(swatches, swatches, REFERENCE_SWATCHES)
                    ##swatches_f_xyY = colour.XYZ_to_xyY(colour.RGB_to_XYZ(swatches_f, "sRGB", D65))
                    ##colour_checker = colour.characterisation.ColourChecker(
                    ##    f"{os.path.basename(COLOUR_CHECKER_IMAGE_PATHS[i])} - CC",
                    ##    dict(zip(REFERENCE_COLOUR_CHECKER.data.keys(), swatches_f_xyY, strict=False)),
                    ##    D65,
                    ##    colour_checker_rows,
                    ##    colour_checker_columns,
                    ##)

                    ##colour.plotting.plot_multi_colour_checkers(
                    ##    [REFERENCE_COLOUR_CHECKER, colour_checker]
                    ##)

                    ##colour.plotting.plot_image(
                    ##    colour.cctf_encoding(
                    ##        colour.colour_correction(
                    ##            COLOUR_CHECKER_IMAGES[i], swatches, REFERENCE_SWATCHES
                    ##        )
                    ##    )
                    ##)

            ## 最終画像出力部  

            # マスクを重ねた画像を生成
            image_with_masks = colour.cctf_encoding(np.clip(colour_checker_image + masks_i * 0.25, 0, 1))

            encoded_image = colour.cctf_encoding(image_with_masks)
            encoded_image = (encoded_image * 255).clip(0, 255).astype("uint8")
            pil_image = Image.fromarray(encoded_image)
            pil_image.save(f"output_image_{idx}.png")


if __name__ == "__main__":
    main()
