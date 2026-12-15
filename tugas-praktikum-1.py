import argparse
import sys


def parse_numbers(text):
    if isinstance(text, str):
        text = text.replace(",", " ")
        parts = text.split()
    else:
        parts = text

    try:
        return [float(value) for value in parts]
    except (TypeError, ValueError) as exc:
        raise ValueError("Semua input harus berupa angka.") from exc


def longest_increasing_subsequence(numbers, strict=True):
    if not numbers:
        return [], []

    n = len(numbers)
    lengths = [1] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if strict:
                valid = numbers[i] < numbers[j]
            else:
                valid = numbers[i] <= numbers[j]
            if valid:
                lengths[i] = max(lengths[i], lengths[j] + 1)

    maximum_length = max(lengths)
    subsequence_indices = []
    remaining = maximum_length
    previous_index = -1
    previous_value = None

    while remaining > 0:
        candidates = []
        for i, length in enumerate(lengths):
            if i <= previous_index or length != remaining:
                continue
            if previous_value is not None:
                valid = (
                    numbers[i] > previous_value
                    if strict
                    else numbers[i] >= previous_value
                )
                if not valid:
                    continue
            candidates.append(i)

        selected_index = min(
            candidates,
            key=lambda i: (numbers[i], i),
        )
        subsequence_indices.append(selected_index)
        previous_index = selected_index
        previous_value = numbers[selected_index]
        remaining -= 1

    subsequence = [numbers[i] for i in subsequence_indices]
    return subsequence, subsequence_indices


def format_number(number):
    return str(int(number)) if number.is_integer() else str(number)


def build_parser():
    parser = argparse.ArgumentParser(
        description="Menemukan subsequence menaik terpanjang."
    )
    parser.add_argument(
        "numbers",
        nargs="*",
        help="Deret angka, dipisahkan spasi atau koma.",
    )
    parser.add_argument(
        "-n",
        "--nondecreasing",
        action="store_true",
        help="Izinkan nilai yang sama (a[i] <= a[i+1]).",
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.numbers:
        text = " ".join(args.numbers)
    else:
        text = input("Masukkan deret angka (pisahkan dengan spasi atau koma): ").strip()
        if not text:
            print("Input tidak boleh kosong.")
            return 1

    try:
        numbers = parse_numbers(text)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    subsequence, indices = longest_increasing_subsequence(
        numbers, strict=not args.nondecreasing
    )
    print("Deret input       :", " ".join(format_number(n) for n in numbers))
    print("Panjang maksimum  :", len(subsequence))
    print("Subsequence       :", " ".join(format_number(n) for n in subsequence))
    print("Posisi (1-based)  :", " ".join(str(i + 1) for i in indices))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())