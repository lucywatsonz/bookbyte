from bookbyte.cli import add, load

def test_add_inserts_minimal():
    db = {'reading':[], 'finished':[], 'wishlist':[]}
    add(db, 'reading', 'Clean Code')
    assert db['reading'][0]['title'] == 'Clean Code'
