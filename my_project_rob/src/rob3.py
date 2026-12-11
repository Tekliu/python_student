from lxml import html 

with open('D:\Code\html css\exp.html', 'r', encoding='utf-8') as f:
    content = f.read()
    doc=html.fromstring(content)
    # print(doc)    doc是一个html对象树节点
    # print(type(doc)) doc是一个文件对象
    datahead = doc.xpath('//table/thead/tr/th/text()')  # 获取所有的td标签的文本内容
    print(datahead)
    print('-----------------')
    # 以列表形式返回   / 表示从根节点开始查找 //任意位置 
    # tr_list = doc.xpath('//table/tbody/tr')  # 获取所有的td标签的文本内容
    # print(tr_list)
    # for tr in tr_list:
    #     print(tr.xpath('./td/text()'))
    td_list = doc.xpath('//table/tbody/tr[1]/td')  # 获取所有的td标签的文本内容
    print(td_list)
    print('-----------------')
    for td in td_list:
        print(td.xpath('./text()'))  # 获取td标签的文本内容
    p_list = doc.xpath('//p[@class="stock"]')  # 获取所有的p标签的文本内容
    print(p_list)
    for p in p_list:    
        print(p.xpath('./text()'))  # 获取p标签的文本内容
    img_list=doc.xpath(' //img/@src')  # 获取所有的img标签的src属性
    for img in img_list:
        print(img)
        print('-----------------')
    href_list=doc.xpath('//a/@href')  # 获取所有的a标签的href属性
    for href in href_list:
        print(href)
        print('-----------------')