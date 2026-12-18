class Human1():
    def set_name_like(self, age, like):
        self.age = age
        self.like = like
        
    def info(self):
        print(f"나이:{self.age} 좋아하는것:{self.like}")
        
    def get_info(self):
        return f"나이:{self.age} 좋아하는것:{self.like}"
        
jang = Human1()
lee = Human1()

jang.set_name_like(15, "apple")
jang.info()

lee.set_name_like(10, "banana")
lee.info()

msg = jang.get_info()
print(msg)
print(lee.get_info())
print(type(msg))