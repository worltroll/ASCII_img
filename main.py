from PIL import Image
from rgbprint import rgbprint


DCT1 = {
    100: "@",
    90: "H",
    80: "#",
    70: "2",
    60: "a",
    50: "o",
    40: "?",
    30: "+",
    20: "^",
    10: ".",
    0: " "
}

RUS_LET_DCT = {
    100: "Ж",
    90: "Д",
    80: "Ц",
    70: "Ъ",
    60: "Л",
    50: "ы",
    40: "а",
    30: "о",
    20: "х",
    10: "с",
    0: " "
}


def get_delimeters(img):
    x, y = Image.open(img).size
    return [i for i in range(1, min(x, y) + 1) if x % i == 0 and y % i == 0]


def return_average_bw(img, xs, ys, delimetr, is_black=True):
    all = 255 * delimetr ** 2
    total = 0
    for y in range(ys, ys + delimetr):
        for x in range(xs, xs + delimetr):
            total += (255 - img.getpixel((x, y))) if is_black else img.getpixel((x, y))
    return int((all - total) / all * 100)


def return_average_color(img, xs, ys, delimetr):
    lst = [0, 0, 0]
    for y in range(ys, ys + delimetr):
        for x in range(xs, xs + delimetr):
            curr_color = img.getpixel((x, y))
            for i, num in enumerate(curr_color):
                lst[i] += num
    return list(map(lambda x: int(x / delimetr ** 2), lst))


def percentage_to_char(percentage, dct=DCT1, is_black=True):
    lst = [abs(i - percentage) for i in dct.keys()]
    if is_black:
        try:
            return dct[percentage + min(lst)]
        except KeyError:
            return dct[percentage - min(lst)]
    else:
        try:
            return dct[percentage + max(lst)]
        except KeyError:
            return dct[percentage - max(lst)]


def print_ASCII(img, delimetr, dct=RUS_LET_DCT, is_colored=True, is_black=True):
    xm, ym = img.size

    print("\n\n")
    for y in range(0, ym, delimetr):
        for x in range(0, xm, delimetr):
            ch = percentage_to_char(return_average_bw(img.convert("L"), x, y, delimetr), dct=dct, is_black=is_black)
            if is_colored:
                rgbprint(ch, color=return_average_color(img, x, y, delimetr), end="")
            else:
                print(ch, end="")
        print()
    print("\n\n")


if __name__ == "__main__":
    img_name = input("Введите имя файла: ")
    print(f"\n{' '.join(map(str, get_delimeters(img_name)))}")
    print_ASCII(Image.open(img_name), int(input("Из чисел выше выберите шаг символа: ")))