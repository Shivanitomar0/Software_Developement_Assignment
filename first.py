below_20 = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine",
            "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
            "Seventeen", "Eighteen", "Nineteen"]

tens_list = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]


def get_words(n):
    result = ""

    if n >= 100:
        result += below_20[n // 100] + " Hundred "
        n = n % 100

    if n >= 20:
        result += tens_list[n // 10] + " "
        n = n % 10

    if n > 0:
        result += below_20[n]

    return result.strip()


def number_to_words(n):
    if n == 0:
        return "Zero"

    if n < 0:
        return "Minus " + number_to_words(-n)

    result = ""

    if n >= 1000000000:
        result += get_words(n // 1000000000) + " Billion "
        n = n % 1000000000

    if n >= 1000000:
        result += get_words(n // 1000000) + " Million "
        n = n % 1000000

    if n >= 1000:
        result += get_words(n // 1000) + " Thousand "
        n = n % 1000

    if n > 0:
        result += get_words(n)

    return result.strip()


n = int(input("Enter a number: "))
print(number_to_words(n))
