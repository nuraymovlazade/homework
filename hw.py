###capitalize
##def capitalize(s):
##    netice=""
##
##    for i in range(len(s)):
##        c = s[i]
##
##        if i == 0: #ilk herf
##            if "a" <= c <= "z":
##                c = chr(ord(c)-32)
##                
##        else:
##            if "A" <= c <= "Z":
##                c = chr(ord(c)+32)
##
##        netice += c
##
##    return netice
##
##sentence=input("cumleni daxil edin:")
##print(capitalize(sentence))


###swapcase
##def swapcase(s):
##    netice = ""
##
##    for c in s:
##        if "a" <= c <="z":
##            c = chr(ord(c)-32)
##
##        elif "A" <= c<= "Z":
##            c = chr(ord(c)+32)
##
##        netice += c
##
##    return netice
##
##sentence=input("cumleni daxil edin:")
##print(swapcase(sentence))


###isalpha
##def isalpha(s):
##    for c in s:
##        if not("a" <= c <= "z" or "A" <= c <= "Z"):
##            return False
##
##    return True
##
##sentence=input("cumleni daxil edin:")
##print(isalpha(sentence))


###isdigit
##def isdigit(s):
##    for c in s:
##        if not("0" <= c <= "9"):
##            return False
##
##    return True
##
##sentence=input("cumleni daxil edin:")
##print(isdigit(sentence))


###mytitle
##def my_title ( a ):
##    s = ''
##    t = 0
##    i = 0
##    while i < len ( a ) :
##        if t == 0 and ( 'a' <= a [i] <= 'z'  or  'A' <= a [i] <= 'Z' ):
##            if 'a' <= a [i] <= 'z':
##                s += chr ( ord ( a [i] ) - 32 )
##            else:
##                s += a [i]
##            t = 1
##        elif ( 'a' <= a [i] <= 'z' ) or ( 'A' <= a [i] <= 'Z' ):
##            if 'A' <= a [i] <= 'Z':
##                s += chr ( ord ( a [i] ) + 32 )
##            else:
##                s += a [i]
##        elif a [i] == ' ' :
##            s += a [i]
##            t = 0
##        i += 1
##    return s
##
##sentence = input("cumleni daxil edin:")
##print ( my_title ( sentence ) )


#count
##def lenl ( a ):
##    s = 0
##    for i in a:
##        s += 1
##    return s
##
##def count ( a, b ):
##    n = lenl ( a )
##    m = lenl ( b )
##    t = 0
##    i = 0
##    while i <= n - m:
##        if a [ i : i + m ] == b:
##            t += 1
##            i += m
##        else:
##            i += 1
##    return t
##
##cumle = input('Cumleni daxil edin: ')
##sayilan = input('simvol daxil edin: ')
##print ( count ( cumle , sayilan ) )


#replace
##def lenl ( a ):
##    s = 0
##    for i in a:
##        s += 1
##    return s
##
##def replace ( a , b , c , t ):
##    s = ''
##    m = lenl ( a )
##    n = lenl ( b )
##    i = 0
##    say = 0
##    if b == '':
##        return a
##    while i <= m - n:
##        if a [ i : i + n ] == b and say != t:
##            s += c
##            i += n
##            say += 1
##        else:
##            s += a [ i ]
##            i += 1
##    s += a [ i: ]
##    return s
##
##cumle = input('Cumleni daxil edin: ')
##soz = input('evez olunacaq simvollari daxil edin: ')
##yeni = input('Yeni setri daxil edin: ')
##say = int(input('Nece denesi evez olunacaqsa, daxil edin: '))
##print ( replace ( cumle , soz , yeni , say ) )







