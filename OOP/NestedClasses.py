class Women:
    title = 'обьект класса для поля title'
    photo = 'обьект класса для поля photo'
    ordering = 'обьект класса для поля ordering'

    def __init__(self, user, psw):
        self._user = user
        self._psw = psw
        self.meta = self.Meta(user + '@' + psw)

    class Meta:
        ordering = ['id']

        def __init__(self, access):
            self.access = access




w = Women('alice', '123456')

#print(w.Meta.ordering)
#print(w.ordering)
print(w.__dict__)
print(w.meta.__dict__)