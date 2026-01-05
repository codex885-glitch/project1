def draw_ascii_portrait():
    """
    Manual ASCII Portrait
    Logic Mapping:
    0 = Background
    1 = Curly Hair
    2 = Face / Skin
    3 = Eyes / Facial features
    4 = Beard / Moustache
    5 = Kurta / Clothing
    """

    pixel_map = [
        [0,0,1,1,1,1,1,1,1,0,0],   # Hair top
        [0,1,1,1,1,1,1,1,1,1,0],   # Hair volume
        [1,1,1,2,2,2,2,2,1,1,1],   # Hair framing face
        [1,1,2,2,2,2,2,2,2,1,1],   # Forehead
        [0,1,2,3,2,2,2,3,2,1,0],   # Eyes
        [0,1,2,2,2,2,2,2,2,1,0],   # Cheeks
        [0,0,2,2,4,4,4,2,2,0,0],   # Moustache
        [0,0,0,2,4,4,4,2,0,0,0],   # Beard
        [0,0,0,2,2,2,2,2,0,0,0],   # Jaw
        [0,0,5,5,5,5,5,5,5,0,0],   # Kurta neck
        [5,5,5,5,5,5,5,5,5,5,5],   # Kurta body
    ]

    print("\n--- ASCII PORTRAIT ---\n")

    for row in pixel_map:
        line = ""
        for pixel in row:

            if pixel == 0:
                line += "  "

            elif pixel == 1:
                line += "**"   # Curly hair texture

            elif pixel == 2:
                line += "# "   # Face / skin

            elif pixel == 3:
                line += "o "   # Eyes

            elif pixel == 4:
                line += "++"   # Beard / moustache

            elif pixel == 5:
                line += "##"   # Kurta / clothing

            else:
                line += "??"

        print(line)


# Run the portrait
draw_ascii_portrait()
