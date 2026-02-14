from django import template 

register = template.Library()
@register.filter(name='get_item')
def get_item(dictionary,key):
    if isinstance(dictionary,dict):
        return dictionary.get(str(key), 0)
    return 0

'''Django Template Filter – mane HTML file e jeno Python er dictionary theke value ber kora jay.
#Django theke template module import kore. Eta lagbe jeno amra custom filter banate pari.
# Eta ekta Library object create kore. Er maddhome amra Django ke bolte pari:
"Hey Django! Ei filter gula ami template e use korte chai. "Ami ekta filter banacchi jeta naam get_item."
Ei filter ta pore HTML file e use kora jabe like:Eta holo function. Ei function e 2 ta input lagbe:
dictionary – mane ekta Python er dictionary key – je key diye value ta ber korte chai
dictionary.get(str(key), 0) mane: jei key pass kora hoise seta diye value ber korbe jodi oi key na thake,
 tahole 0 return korbe'''