import sys
grade_to_gpa = {
    "A":4.0,
    "B":3.0,
    "C":2.0,
    "D":1.0,
    "F":0
} #字典，代表等级与学分的关系

total_credit = 0.0 #初始化总学分
total_point = 0.0  #初始化总绩点
i = 0
while True:
    grade = input().strip()
    if grade.lower() == 'false':
        break
    credit = float(input().strip())
    gpa = grade_to_gpa[grade]
    total_credit += credit
    total_point += credit * gpa
if total_credit != 0:#判断学分是否不等于0
    avg_gpa = total_point / total_credit#均分等于总绩点/总学分，即每门课学分乘上单门课绩点，求和后，对学分求均值
    print('%.2f'%avg_gpa)#结果保留两位小数