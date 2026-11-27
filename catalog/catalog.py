from dataclasses import dataclass, field
from .errors import *
from string import ascii_letters as s
import json
from uuid import uuid4

@dataclass
class Media:
    name: str
    category: str
    year: int
    duration: int #в минутах
    creator: str
    tag: str=field(default='')
    def __post_init__(self):
        self.check()
    def check(self):
        if not (self.name and self.category and self.year and self.duration and self.creator):
            raise ItemError("Пустой аттрибут")
        if not isinstance(self.year, int) or isinstance(self.year, bool):
            raise ItemError("Неправильный год")
        if not isinstance(self.duration, int) or self.duration<=0 or isinstance(self.duration, bool):
            raise ItemError("Неправильная длительность")
class Catalog:
    def __init__(self):
        self.a={}
        self.last=-1
        self.prev=''
        self.previd=''
        self.noprevid=False
    def undo(self):
        if self.last==-1:
            raise CatalogError("Отсутствие предыдущих операций")
        elif self.last==1:
            self.a={i:self.a[i] for i in self.a if i!=self.previd}
            self.last=-1
        else:
            b={}
            if self.noprevid:
                self.noprevid=False
                b=self.a
                b[self.prev.tag]=self.prev
            else:
                for j in self.a:
                    if j==self.previd:
                        b[self.prev.tag]=self.prev
                    b[j]=self.a[j]
            self.a=b
            self.last=-1
        return 0
    def add(self, item):
        if not item.tag:
            ident=str(uuid4())
            item.tag=ident
        if item.tag in self.a:
            raise CatalogError("ID уже использутеся")
        self.a[item.tag]=item
    def get(self, tag):
        try:
            return self.a[tag]
        except:
            raise CatalogError("Неизвестный ID")
    def remove(self, tag):
            next=False
            for j in self.a:
                if j==tag:
                    self.prev=self.a[j]
                    next=True
                elif next:
                    self.previd=j
                    break
            if not self.previd:
                self.noprevid=True
            if next==False:
                raise CatalogError("Неизвестный ID")
            self.a={i:self.a[i] for i in self.a if i!=tag}
            self.last=2
    def find_by_category(self, category):
        exists=0
        result=[]
        for i in self.a:
            if self.a[i].category==category:
                exists=1
                result.append(self.a[i])
        return result if exists else "Категория не найдена"
    def find_by_name(self, name):
            result=[]
            for i in self.a:
                for j in range(len(name)):
                    if name[j]==self.a[i].name[j] or ((self.a[i].name[j] in s and name[j] in s) and abs(s.index(self.a[i].name[j])-s.index(name[j]))==26):
                        pass
                    else:
                        break
                else:
                    result.append(self.a[i])
            return result if result else "Имя не найдено"
    def __len__(self):
        return len(self.a)
    def __iter__(self):
        for i in self.a:
            print(self.a[i])
        return [self.a[i] for i in self.a]
    def __contains__(self, id):
        print(id in self.a)
def savejson(filename, cat):
    with open(filename+'.json', 'w', encoding='utf-8') as f:
        f.write('{\n')
        f.write('"format_version":1,\n')
        f.write('"items":[\n')
        isfirst=1
        for i in cat.a:
            if not isfirst:
                f.write(',\n')
            else:
                isfirst=0
            json.dump(cat.a[i].__dict__, f, ensure_ascii=False, indent=4)
        f.write('\n]\n')
        f.write('}')
def loadjson(filename,cat):
        timelist={}
        ind=0
        try:
            c=open(filename+'.json', 'r')
            c.close()
        except:
            raise FileError("Файл не найден")
        with open(filename+'.json', 'r', encoding='utf-8') as f:
            try:
                n=json.load(f)
            except:
                raise FileError("Поврежденный файл")
            for i in n:
                if ind==0 and (i!='format_version' or n[i]!=1):
                    raise FormatError("Неизвестный формат")
                elif ind==1:
                    if (i!='items' or not isinstance(n[i], list)):
                        raise FormatError("Неизвестная структура")
                    else:
                        for j in n[i]:
                            if j!=Media(*[j[k] for k in j]).__dict__:
                                raise FormatError("Неизвестная структура")
                            else:
                                if Media(*[j[k] for k in j]).tag in timelist:
                                    raise CatalogError("Существующий ID")
                                timelist[Media(*[j[k] for k in j]).tag]=Media(*[j[k] for k in j])
                ind+=1
        for i in timelist:
            cat.add(timelist[i])
