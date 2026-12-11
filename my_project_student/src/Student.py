class Student:
    def __init__(self, name, age, score_math, score_english, score_chinese):
        self.name = name
        self.age = age
        self.score_math = score_math
        self.score_english = score_english
        self.score_chinese = score_chinese
    def total_score(self):
        return self.score_math + self.score_english + self.score_chinese
    def __str__(self):
        """
            姓名：{self.name}
            年龄：{self.age}
            数学成绩：{self.score_math}
                英语成绩：{self.score_english}
                语文成绩：{self.score_chinese}
                """
        return f"姓名:{self.name}\r\n年龄:{self.age}\r\n数学成绩:{self.score_math}\r\n英语成绩:{self.score_english}\r\n语文成绩:{self.score_chinese}\r\n总成绩:{self.total_score()}"
    def update_scores(self, new_score_math=None, new_score_english=None, new_score_chinese=None):
        if new_score_math is not None:
            self.score_math = new_score_math
        if new_score_english is not None:
            self.score_english = new_score_english
        if new_score_chinese is not None:
            self.score_chinese = new_score_chinese
class edumanager:
    system_name = "学生管理系统"
    system_version = "1.0"
    def __init__(self):
        self.students = []
    # 添加学生
    def add_student(self,student_name:str):
        if student_name in self.students:
            print("该学生已存在！")
            return
        print(f"student {student_name} 添加成功！")
        chinese=int(input(f"请输入{student_name}的语文成绩："))
        english=int(input(f"请输入{student_name}的英语成绩："))
        math=int(input(f"请输入{student_name}的数学成绩："))
        if chinese<0 or chinese>100 or english<0 or english>100 or math<0 or math>100:
            print("输入的分数有误！")
            return
        else:
            print("输入的分数正确！")
            stu=Student(student_name, 18, chinese, english, math)
            self.students.append(stu)
            print(f"student {student_name} 成绩添加成功！")
    #修改学生
    def update_student(self, student_name: str):
        for s in self.students:
            if s.name == student_name:
                print(f"student {student_name} 正在修改成绩！")
                math=int(input(f"请输入{student_name}的数学成绩："))
                chinese=int(input(f"请输入{student_name}的语文成绩："))
                english=int(input(f"请输入{student_name}的英语成绩："))
                if math<0 or math>100 or chinese<0 or chinese>100 or english<0 or english>100:
                    print("输入的分数有误！")
                    return
                else:
                    print("输入的分数正确！")
                    s.update_scores(new_score_math=math, new_score_chinese=chinese, new_score_english=english)
                    print(f"student {student_name} 成绩修改成功！")
                    return
        else:
            print(f"student {student_name} 不存在！")
    def delete_student(self, student_name: str):
        for s in self.students:
            if s.name == student_name:
                self.students.remove(s)
                print(f"student {student_name} 删除成功！")
                return
        else:
            print(f"student {student_name} 不存在！")
    def show_students(self):
        for s in self.students:
            print(s)
    def main(self):
        while True:
            print(f"欢迎使用{self.system_name} v{self.system_version}")
            print("1. 添加学生")
            print("2. 修改学生")
            print("3. 删除学生")
            print("4. 显示所有学生")
            print("5. 退出系统")
            choice = input("请选择：")
            if choice == "1":
                student_name = input("请输入学生姓名：")
                self.add_student(student_name)
            elif choice == "2":
                student_name = input("请输入要修改的学生姓名：")
                self.update_student(student_name)
            elif choice == "3":
                student_name = input("请输入要删除的学生姓名：")
                self.delete_student(student_name)
            elif choice == "4":
                self.show_students()
            elif choice == "5":
                print("谢谢使用！")
                return
            else:
                print("输入错误！请重新选择！")
            
            
            

       
        

if __name__ == '__main__':
    a=Student("Tekliu", 18, 90, 85, 95)
    manager=edumanager()
    manager.add_student('q11')
    
    