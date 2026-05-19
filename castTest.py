import sys
import StatusCode
import os
import json

userCard_dic = {}
user_dic = {}

def AddUser():
    while True:
        name = input("please input your name:\n")
        if not StatusCode.CheckEmpty(name, "姓名"):
            print("名字不得为空")
            continue

        phone = input("please input your phone:\n")
        if not StatusCode.CheckEmpty(phone, "电话"):
            print("电话不得为空")
            continue

        Occupation = input("please input your Occupation:\n")
        if not StatusCode.CheckEmpty(Occupation, "职业"):
            print("职业不得为空")
            continue

        address = input("please input your address:\n")
        if not StatusCode.CheckEmpty(address, "地址"):
            print("地址不得为空")
            continue

        checkResult = StatusCode.CheckUserInformation(name, phone, userCard_dic)
        if checkResult == StatusCode.StatusCode.OK:
            userCard_dic[name] = {
                "name" : name,
                "phone":phone,
                "Occupation" : Occupation,
                "address" : address
            }
            print(f"用户 {name} 添加成功！")
            print(f"当前用户列表：{userCard_dic}")
            saveData()
            break
        else:
            print(f"信息无效：{checkResult.message}")
            continue

def DeleteUser():
    while True:
        name = input("请输入要删除的用户姓名: \n")
        if not StatusCode.CheckEmpty(name, "姓名"):
            continue
        # 检查用户是否存在
        checkResult = StatusCode.CheckUserExist(name, userCard_dic)
        if checkResult != StatusCode.StatusCode.OK:
            print(f"❌ {checkResult.message}")
            choice = input("是否重新输入？(y/n): ").strip().lower()
            if choice != 'y':
                break
            continue

        # 确认删除
        confirm = input(f"确认删除用户 '{name}'？(y/n): ").strip().lower()
        if confirm == 'y':
            del userCard_dic[name]
            print(f"✅ 用户 '{name}' 删除成功！")
            saveData()
            if userCard_dic:
                print(f"当前用户列表：{list(userCard_dic.keys())}")
            else:
                print("当前用户列表为空")
            break
        else:
            print("已取消删除操作")
            break

def UpdateUser():
    while True:
        name = input("请输入要修改的用户姓名: \n")
        if not StatusCode.CheckEmpty(name, "姓名"):
            continue

        result = StatusCode.CheckUserExist(name, userCard_dic)
        if result != StatusCode.StatusCode.OK:
            print(f"❌ {result.message}")
            choice = input("是否重新输入？(y/n): ").strip().lower()
            if choice != 'y':
                break
            continue

        # 显示旧信息
        old_info = userCard_dic[name]
        print(f"\n当前用户信息：姓名={old_info['name']}, 电话={old_info['phone']}, 职业={old_info['Occupation']}, 地址={old_info['address']}")

        print("========= 请输入新的用户信息（回车保留原值）=========")

        newPhone = input(f"新电话 [{old_info['phone']}]: \n").strip()
        if not newPhone:
            newPhone = old_info['phone']
        elif len(newPhone) != 11:
            print("❌ 手机号必须为11位，将保留原值")
            newPhone = old_info['phone']
        elif newPhone != old_info['phone']:
            # 检查新手机号是否被其他用户占用
            phone_conflict = False
            for n, info in userCard_dic.items():
                if n != name and info['phone'] == newPhone:
                    print(f"❌ 电话已被用户 '{n}' 占用")
                    phone_conflict = True
                    break
            if phone_conflict:
                continue

        newOccupation = input(f"新职业 [{old_info['Occupation']}]: \n").strip()
        if not newOccupation:
            newOccupation = old_info['Occupation']

        newAddress = input(f"新地址 [{old_info['address']}]: \n").strip()
        if not newAddress:
            newAddress = old_info['address']

        # 确认修改
        confirm = input(f"\n确认修改用户 '{name}' 的信息？(y/n): ").strip().lower()
        if confirm == 'y':
            userCard_dic[name] = {
                "name" : name,
                "phone":newPhone,
                "Occupation" : newOccupation,
                "address" : newAddress}

            print("✅ 信息修改成功")
            print(f"当前用户：{userCard_dic[name]}")
            saveData()
            break
        else:
            print("已取消修改操作")
            break
# 精准查询
def PreciseQuery():
    while True:
        name = input("请输入要查询的用户姓名: \n")
        if not StatusCode.CheckEmpty(name, "姓名"):
            continue

        check = StatusCode.CheckUserExist(name, userCard_dic)
        if check != StatusCode.StatusCode.OK:
            print(f"❌ {check.message}")
            choice = input("是否重新输入？(y/n): ").strip().lower()
            if choice != 'y':
                break
            continue

        # 用户存在，遍历显示信息
        info = userCard_dic[name]
        print(f"\n========== 用户信息 ==========")
        print(f"姓名：{info['name']}")
        print(f"电话：{info['phone']}")
        print(f"职业：{info['Occupation']}")
        print(f"地址：{info['address']}")
        print("==============================")

        choice = input("\n是否继续查询？(y/n): ").strip().lower()
        if choice != 'y':
            break

def FuzzyQuery():
    while True:
        keyword = input("请输入用户名关键词: ").strip()
        if not StatusCode.CheckEmpty(keyword, "姓名"):
            continue

        matched = {name: info for name, info in userCard_dic.items() if keyword in name}

        if not matched:
            choice = input(f"\n未找到包含 '{keyword}' 的用户,是否重新输入?(y/n): ").strip().lower()
            if choice != 'y':
                break
            continue

        items = list(matched.items())
        total = len(items)
        per_page = 5
        total_page = (total + per_page - 1) // per_page
        current_page = 1

        while True:
            print(f"====================名片列表(第{current_page}/{total_page}页)===================")
            print(f"{'序号':<4} {'姓名':<8} {'电话':<12} {'职业':<12}")
            print("-" * 50)
            start = (current_page - 1) * per_page
            end = start + per_page
            for idx, (name, info) in enumerate(items[start:end], start + 1):
                print(f"{idx:<4} {info['name']:<8} {info['phone']:<12} {info.get('Occupation', ''):<12}")
            print("-" * 50)

            cmd = input("[n]:下一页 [p]:上一页 [q]:退出当前查询 ").strip().lower()
            if cmd == 'n':
                if current_page < total_page:
                    current_page += 1
                else:
                    print("已经是最后一页")
            elif cmd == 'p':
                if current_page > 1:
                    current_page -= 1
                else:
                    print("已经是第一页")
            elif cmd == 'q':
                break
            else:
                print("无效输入")

        choice = input("\n是否继续模糊查询?(y/n): ").strip().lower()
        if choice != 'y':
            break
def saveData():
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(userCard_dic, f, ensure_ascii=False, indent=2)

def loadData():
    if os.path.exists('data.json'):
        with open('data.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            userCard_dic.update(data)

def Quit():
    sys.exit()
