import pytest
from pathlib import Path
from catalog.catalog import Catalog, Media, loadjson, savejson
from catalog.errors import *


    
def objecttesting(correct):
    if correct:
        Media('1', '1', 1, 1, 'one')
    else:
        Media('0', '0', 'zero', 'zero', 'zero')
    return 1

def test_creatingg():
    assert objecttesting(True)==1
def test_creatingb():
    with pytest.raises(ItemError):
        assert objecttesting(False)
def test_add():
    t=Catalog()
    a=Media('1', '1', 1, 1, '1', 'id')
    t.add(a)
    assert t.a=={a.tag:a}
def test_get():
    t=Catalog()
    t.add(Media('1', '1', 1, 1, '1', 'id'))
    assert t.get('id')==Media('1', '1', 1, 1, '1', 'id')
def test_remove():
    t=Catalog()
    a=Media('1', '1', 1, 1, '1', 'id')
    t.add(a)
    t.remove('id')
    assert t.a=={}
def test_duplicateid():
    with pytest.raises(CatalogError):
        t=Catalog()
        t.add(Media('1', '1', 1, 1, '1', 'id'))
        t.add(Media('2', '2', 2, 2, '2', 'id'))
def test_searchc():
    t=Catalog()
    a=Media('1', '1', 1, 1, '1', 'id')
    t.add(a)
    assert t.find_by_category('1')==[a]
def test_searchn():
    t=Catalog()
    a=Media('name', 'category', 1000, 11, 'me')
    t.add(a)
    assert t.find_by_name('Name')==[a]
def test_iter():
    t=Catalog()
    a1=Media('10', '1', 1, 1, '1', 'id1')
    a2=Media('11', '1', 1, 1, '1', 'id2')
    a3=Media('12', '1', 1, 1, '1', 'id3')
    t.add(a1)
    t.add(a2)
    t.add(a3)
    assert t.__iter__()==[a1,a2,a3]
def test_roundtrip():
    t=Catalog()
    a1=Media('10', '1', 1, 1, '1', 'id1')
    a2=Media('11', '1', 1, 1, '1', 'id2')
    a3=Media('12', '1', 1, 1, '1', 'id3')
    t.add(a1)
    t.add(a2)
    t.add(a3)
    savejson('tests/testjson', t)
    t1=Catalog()
    loadjson('tests/testjson', t1)
    assert t.a==t1.a
def test_brokenjson():
    with pytest.raises(FileError):
        t=Catalog()
        loadjson('tests/testjson2', t)
def test_invver():
    with pytest.raises(FormatError):
        t=Catalog()
        loadjson('tests/testjson3', t)
def test_partload():
    with pytest.raises(CatalogError):
        t=Catalog()
        loadjson('tests/testjson4', t)
        assert t.a=={}