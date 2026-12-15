import os
import random
import time

MOVES = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1)
]

class KnightsTour:
    def __init__(self, n, start_x, start_y, closed=False):
        self.n = n
        self.start_x = start_x
        self.start_y = start_y
        self.closed = closed
        self.board = [[-1 for _ in range(n)] for _ in range(n)]
        self.path = []

    def is_valid(self, x, y):
        return 0 <= x < self.n and 0 <= y < self.n and self.board[x][y] == -1

    def get_degree(self, x, y):
        count = 0
        for dx, dy in MOVES:
            if self.is_valid(x + dx, y + dy):
                count += 1
        return count

    def is_adjacent_to_start(self, x, y):
        for dx, dy in MOVES:
            if x + dx == self.start_x and y + dy == self.start_y:
                return True
        return False

    def solve(self):
        if self.n == 1:
            self.board[0][0] = 1
            self.path = [(0, 0)]
            return True
        if self.n < 5:
            return False
        if self.closed and self.n % 2 != 0:
            return False

        self.board[self.start_x][self.start_y] = 1
        self.path = [(self.start_x, self.start_y)]

        if self._backtrack(self.start_x, self.start_y, 2):
            return True
        return False

    def _backtrack(self, curr_x, curr_y, step):
        if step > self.n * self.n:
            if self.closed:
                return self.is_adjacent_to_start(curr_x, curr_y)
            return True

        next_moves = []
        for dx, dy in MOVES:
            nx, ny = curr_x + dx, curr_y + dy
            if self.is_valid(nx, ny):
                degree = self.get_degree(nx, ny)
                next_moves.append((degree, nx, ny))

        next_moves.sort(key=lambda item: item[0])

        for _, nx, ny in next_moves:
            self.board[nx][ny] = step
            self.path.append((nx, ny))

            if self._backtrack(nx, ny, step + 1):
                return True

            self.board[nx][ny] = -1
            self.path.pop()

        return False

    def print_board(self, custom_board=None):
        grid = custom_board if custom_board is not None else self.board
        cell_width = len(str(self.n * self.n)) + 2
        border = "+" + ("-" * cell_width + "+") * self.n

        print(border)
        for row in grid:
            row_str = "|"
            for val in row:
                if val == -1:
                    row_str += ".".center(cell_width) + "|"
                elif val == "K":
                    row_str += "K".center(cell_width) + "|"
                else:
                    row_str += str(val).center(cell_width) + "|"
            print(row_str)
            print(border)

    def animate_solution(self, delay=0.25):
        temp_board = [[-1 for _ in range(self.n)] for _ in range(self.n)]
        for step, (x, y) in enumerate(self.path, start=1):
            os.system("cls" if os.name == "nt" else "clear")
            print(f"Simulasi Knight's Tour ({self.n}x{self.n}) - Langkah {step}/{self.n * self.n}")
            temp_board[x][y] = "K"
            self.print_board(temp_board)
            temp_board[x][y] = step
            time.sleep(delay)

    def save_to_file(self, filename="hasil_knights_tour.txt"):
        cell_width = len(str(self.n * self.n)) + 2
        border = "+" + ("-" * cell_width + "+") * self.n

        with open(filename, "w", encoding="utf-8") as f:
            jenis = "Closed Tour" if self.closed else "Open Tour"
            f.write(f"HASIL THE KNIGHT'S TOUR ({self.n}x{self.n} - {jenis})\n")
            f.write(f"Posisi Awal: ({self.start_x}, {self.start_y})\n\n")
            f.write(border + "\n")
            for row in self.board:
                row_str = "|" + "".join(str(val).center(cell_width) + "|" for val in row)
                f.write(row_str + "\n")
                f.write(border + "\n")
            f.write("\nUrutan Koordinat (baris, kolom):\n")
            f.write(" -> ".join(f"({x},{y})" for x, y in self.path) + "\n")
        print(f"\n[OK] Hasil berhasil disimpan ke '{filename}'")


def get_valid_int(prompt, min_val, max_val):
    while True:
        try:
            val = int(input(prompt))
            if min_val <= val <= max_val:
                return val
            print(f"Masukkan angka antara {min_val} sampai {max_val}.")
        except ValueError:
            print("Input tidak valid. Harap masukkan angka bulat.")


def main():
    while True:
        print("\n" + "=" * 30)
        print("      THE KNIGHT'S TOUR     ")
        print("=" * 30)

        n = get_valid_int("1. Masukkan ukuran papan N (contoh: `8` untuk 8x8): ", 1, 20)

        print("\n2. Pilih metode penentuan posisi awal:")
        print("   [1] Input manual (baris, kolom)")
        print("   [2] Posisi acak (random)")
        pos_choice = get_valid_int("   Pilihan (1/2): ", 1, 2)

        if pos_choice == 1:
            start_x = get_valid_int(f"   Masukkan baris awal (0 - {n-1}): ", 0, n - 1)
            start_y = get_valid_int(f"   Masukkan kolom awal (0 - {n-1}): ", 0, n - 1)
        else:
            start_x = random.randint(0, n - 1)
            start_y = random.randint(0, n - 1)
            print(f"   -> Posisi awal acak terpilih: ({start_x}, {start_y})")

        print("\n3. Pilih jenis tur:")
        print("   [1] Open Tour   (berakhir di mana saja)")
        print("   [2] Closed Tour (berakhir di kotak yang bisa kembali ke awal)")
        tour_choice = get_valid_int("   Pilihan (1/2): ", 1, 2)
        is_closed = (tour_choice == 2)

        print("\nMencari solusi...")
        start_time = time.perf_counter()
        tour = KnightsTour(n, start_x, start_y, closed=is_closed)
        found = tour.solve()
        elapsed = time.perf_counter() - start_time

        if found:
            print(f"\n[BERHASIL] Solusi ditemukan dalam {elapsed:.4f} detik!\n")
            tour.print_board()

            if input("\nIngin melihat animasi pergerakan kuda? (y/n): ").strip().lower() == "y":
                tour.animate_solution(delay=0.5)

            if input("Ingin menyimpan hasil ke file .txt? (y/n): ").strip().lower() == "y":
                tour.save_to_file()
        else:
            print(f"\n[GAGAL] Tidak ditemukan solusi untuk papan {n}x{n} dengan konfigurasi tersebut.")
            if is_closed and n % 2 != 0:
                print("Catatan: Secara matematis, Closed Tour tidak mungkin terjadi pada papan berukuran ganjil.")

        if input("\nCoba konfigurasi lain? (y/n): ").strip().lower() != "y":
            print("Terima kasih telah menggunakan program ini!")
            break


if __name__ == "__main__":
    main()