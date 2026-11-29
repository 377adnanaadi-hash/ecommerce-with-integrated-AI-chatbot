from django import template

register=template.Library()

@register.filter(name='split')#name=spliter enn ittath tag il ath name ano call akan vendath a name annu ivide kodukandath
def spliter(list_data,size):        
    split=[]
    i=0
    for data in list_data:
        split.append(data)
        i=i+1
        if i==size:
            yield split
            split=[]
            i=0
    yield split