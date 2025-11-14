greeting = 'Hello, World!'
print(greeting)
whatsup = "What's up?"
question = 'Is your name really "World"?'
print(whatsup)
print(question)
all = '{} {} {}'.format(greeting, whatsup, question) 
print(all)

firstname = 'World'
o2 = 21
hi = "Hi! I'm {}. My atmosphere is {}% oxygen.".format(firstname, o2)
print(hi)

print(len(greeting))

url = 'https://www.nostarch.com'
print(url[0])     # displays: h
print(url[1])     # displays: t

print(url[0:7])   # displays: http://
print(url[7:])    # displays: www.nostarch.com
print(url[-3:])   # displays: com
print(url[11:-4]) # displays: nostarch

urllength = len(url)
urlupper = url.upper()
print(urlupper)
print(url.count('w'))
print(url.count('www'))

css = url.find('://')
scheme = url[:css]
dot1 = url.find('.')
subdomain = url[css+3:dot1]
dot2 = url.find('.', dot1+1)
tld = url[dot2 + 1:]

domain = url[dot1+1:dot2]
