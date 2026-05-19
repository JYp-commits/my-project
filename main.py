from castTest import AddUser, Quit, DeleteUser, UpdateUser, PreciseQuery, FuzzyQuery, loadData


def main():
    loadData()
    while True:
        try:
            Operation = int(input(
                "请输入想要操作的数字 "
                "[0]:退出  [1]:添加  [2]:删除  [3]:修改  [4]:精准查询 [5]:模糊查询\n"
            ))
        except ValueError:
            print("输入无效，请输入数字 0-5")
            continue

        match Operation:
            case 0:
                print("再见！")
                Quit()
            case 1:
                AddUser()
            case 2:
                DeleteUser()
            case 3:
                UpdateUser()
            case 4:
                PreciseQuery()
            case 5:
                FuzzyQuery()
            case _:
                print("无效选项，请输入 0-5")


if __name__ == '__main__' :
    main()
