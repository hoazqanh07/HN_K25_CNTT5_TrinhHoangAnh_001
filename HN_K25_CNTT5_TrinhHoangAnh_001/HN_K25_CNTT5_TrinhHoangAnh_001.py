from tabulate import tabulate

class Player:
    def __init__(self, player_id, name, speed_score, technique_score, goal_score):
        self.id = player_id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score

        self.average_score = 0
        self.performance_type = ""

        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        self.average_score = round(
            self.speed_score * 0.3 +
            self.technique_score * 0.4 +
            self.goal_score * 0.3, 2
        )

    def classify_performance(self):
        if self.average_score < 5:
            self.performance_type = "Dự bị yếu"
        elif self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif self.average_score < 8:
            self.performance_type = "Tốt"
        else:
            self.performance_type = "Ngôi sao"


class PlayerManager:
    def __init__(self):
        self.players = []

    def input_score(self, message):
        while True:
            try:
                score = float(input(message))
                if 0 <= score <= 10:
                    return score
                print("Điểm phải từ 0 đến 10!")
            except ValueError:
                print("Dữ liệu không hợp lệ!")

    def add_player(self):
        print("\n=== THÊM CẦU THỦ MỚI ===")

        player_id = input("Nhập mã cầu thue: ").strip().upper()

        if not player_id:
            print("Mã cầu thủ không đucợ trống!")
            return

        for player in self.players:
            if player.id == player_id:
                print("Mã cầu thủ đã tồn tại!")
                return

        name = input("Nhập họ tên cầu thủ: ").strip()

        if not name:
            print("Họ tên không được để trống!")
            return

        speed_score = self.input_score("Nhập điểm tốc độ: ")
        technique_score = self.input_score("Nhập điểm kỹ thuật: ")
        goal_score = self.input_score("Nhập điểm ghi bàn: ")

        new_player = Player(player_id,name,speed_score,technique_score,goal_score)
        self.players.append(new_player)
        print("Thêm thành công cầu thủ!")

    def show_all(self):
        if not self.players:
            print("Danh sách cầu thủ trống!")
            return
        data = []
        for player in self.players:
            data.append([
                player.id,
                player.name,
                player.speed_score,
                player.technique_score,
                player.goal_score,
                player.average_score,
                player.performance_type
            ])
        print("\n=== DANH SÁCH CẦU THỦ ===")
        print(tabulate(data,headers=("Mã CT","Họ tên","Tốc độ","Kỹ thuật","Ghi bàn","Phong độ","Phân loại"),tablefmt="github"))

    def update_player(self):
        print("\n=== CẬP NHẬT CẦU THỦ ===")

        player_id = input("Nhập mã cầu thủ cần cập nhật: ").strip().upper()

        for player in self.players:
            if player.id == player_id:
                player.speed_score = self.input_score("Nhập điểm tốc độ mới: ")
                player.technique_score = self.input_score("Nhập điểm kỹ thuật mới: ")
                player.goal_score = self.input_score("Nhập điểm ghi bàn mới: ")

                player.calculate_average()
                player.classify_performance()

                print("Cập nhật cầu thủ thành công!")
                return

        print("Không tìm thấy cầu thủ!")
    def delete_player(self):
        print("\n=== XÓA CẦU THỦ ===")

        player_id = input("Nhập mã cầu thủ cần xóa: ").strip().upper()
        for player in self.players:
            if player.id == player_id:
                confirm = input("Bạn có chắc muốn xóa cầu thủ này không? (Y/N): ")
                if confirm.lower() == "y":
                    self.players.remove(player)
                    print("Xóa thành công cầu thủ!")
                elif confirm.lower() == "n":
                    print("Đã hủy thao tác!")
                else:
                    print("Nhập sai!")
                return
        print("Không tìm thấy cầu thủ!")

    def search_player(self):
        print("\n=== TÌM KIẾM CẦU THỦ ===")
        keyword = input("Nhập tên cầu thủ: ").strip().lower()
        result = []
        for player in self.players:
            if keyword in player.name.lower():
                result.append([
                    player.id,
                    player.name,
                    player.speed_score,
                    player.technique_score,
                    player.goal_score,
                    player.average_score,
                    player.performance_type
                ])
        if not result:
            print("Không tìm thấy cầu thủ!")
            return
        print(tabulate(result,headers=("Mã CT","Họ tên","Tốc độ","Kỹ thuật","Ghi bàn","Phong độ","Phân loại"),tablefmt="github"))

    

def show_menu():
    print("""
================ MENU ================
    1. Hiển thị danh sách cầu thủ
    2. Thêm cầu thủ mới
    3. Cập nhật thông tin cầu thủ
    4. Xóa cầu thủ
    5. Tìm kiếm cầu thủ
    6. Thoát
=====================================""")

def main():
    manager = PlayerManager()
    while True:
        show_menu()
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
        except ValueError:
            print("Vui lòng nhập số!")
            continue
        match choice:
            case 1:
                manager.show_all()
            case 2:
                manager.add_player()
            case 3:
                manager.update_player()
            case 4:
                manager.delete_player()
            case 5:
                manager.search_player()
            case 6:
                manager.statistics()
            case 7:
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý cầu thủ bóng đá!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()