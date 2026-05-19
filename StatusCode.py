from enum import Enum

class StatusCode(Enum):
    OK = (200, "成功")
    ERROR = (201, "错误")
    ExistName = (401, "姓名已存在")
    ExistPhone = (402, "电话已存在")
    ExistOccupation = (403, "职业已存在")
    ExistAddress = (405, "地址已存在")
    ERRORPhone = (406, "电话格式错误")
    ERROROccupation = (407, "职业格式错误")
    UserNotFound = (404, "用户不存在")

    def __init__(self, code, message):
        self.code = code
        self.message = message

def CheckEmpty(value, field_name):
    if not value:
        print(f"{field_name}不能为空")
        return False
    return True

def CheckUserInformation(name, phone, userCard_dic):
    for card_name, card_info in userCard_dic.items():
        if card_name == name:
            return StatusCode.ExistName
        if card_info["phone"] == phone:
            return StatusCode.ExistPhone
    if len(phone) != 11:
        return StatusCode.ERRORPhone
    return StatusCode.OK


def CheckUserExist(name, userCard_dic):
    if name in userCard_dic:
        return StatusCode.OK
    return StatusCode.UserNotFound
