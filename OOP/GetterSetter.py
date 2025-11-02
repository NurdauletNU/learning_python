from string import ascii_letters


class Person:
    S_RUS = 'абвгдеёжзийклмнопрстуфхцчшщьыъэюя'
    S_RUS_UPPER = S_RUS.upper()

    def __init__(self, fio, old, ps, weight):
        self.verify_fio(fio)
        self.verify_old(old)
        self.verify_weight(weight)
        self.verify_ps(ps)
        self.__fio = fio.split()
        self.__old = old
        self.__passport = ps
        self.__weight = weight

    @classmethod
    def verify_fio(cls, fio):
        if not isinstance(fio, str):
            raise TypeError('ФИО должно быть строкой')
        f = fio.split()
        if len(f) != 3:
            raise TypeError('Неверный формат записи')
        
        letters = ascii_letters + cls.S_RUS + cls.S_RUS_UPPER
        for s in f:
            if len(s)<1:
                raise TypeError('В ФИО должен быть хотя бы один символ')
            if len(s.strip(letters)) != 0:
                raise TypeError('В ФИО можно использовать только буквенные символы и дефис')
            
    @classmethod
    def verify_old(cls, old):
        if not isinstance(old, int) or not (14<old<60):
            raise TypeError('Возраст должен быть целым числом от 14 до 60')
    
    
    
    @classmethod
    def verify_weight(cls, weight):
        if not isinstance(weight, int) or weight<20:
            raise TypeError('Вес должен быть вещественным от 20 и выше')
        
    @classmethod
    def verify_ps(cls, ps):
        if not isinstance(ps, str):
            raise TypeError('Паспорт должен быть строкой')
        
        s = ps.split()
        if len(s) !=2 or len(s[0]) != 4 or len(s[1]) != 6:
            raise TypeError('неверный формат паспорта')
        for i in s:
            if not i.isdigit():
                raise TypeError('Серия номер паспорта должен быть числами')
            
    @property
    def fio(self):
        return self.__fio
    
    @property
    def old(self):
        return self.__old
    
    @old.setter
    def old(self, new_old):
        self.verify_old(new_old)
        self.__old = new_old

    @property
    def weight(self):
        return self.__weight
    
    @weight.setter
    def weight(self, new_weight):
        self.verify_weight(new_weight)
        self.__weight = new_weight
    
    @property
    def ps(self):
        return self.__passport
    
    @ps.setter
    def ps(self, new_ps):
        self.verify_ps(new_ps)
        self.__passport = new_ps







p = Person('Уаш Нурдаулет Нуржанулы', 31, '9310 223503', 75)
p.old = 44
p.ps='1234 567890'
p.weight = 55
print(p.old)
print(p.ps)
print(p.weight)