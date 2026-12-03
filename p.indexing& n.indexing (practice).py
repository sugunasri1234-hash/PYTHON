Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #POSITIVE INDEXING
>>> a="vijaywada"
>>> a[0]+a[1]+a[2]+a[3]+a[4]
'vijay'
>>> a[5]+a[6]+a[7]+a[8]
'wada'
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]+a[7]+a[8]
'vijaywada'
>>> 
>>> a="where are you"
>>> a[0]+a[1]+a[2]+a[3]+a[4]
'where'
>>> a[6]+a[7]+a[8]
'are'
>>> a[10]+a[11]+a[12]
'you'
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]+a[7]+a[8]+a[9]+a[10]+a[11]+a[12]
'where are you'
>>> 
>>> 
>>> #NEGATIVE INDEXING
>>> a="codegnan"
>>> a[-4]+a[-3]+a[-2]+a[-1]
'gnan'
>>> a[-8]+a[-7]+a[-6]+a[-5]
'code'
>>> a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'codegnan'
>>> 
>>> b="hello world"
>>> b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'world'
>>> b[-11]+b[-10]+b[-9]+b[-8]+b[-7]
'hello'
>>> b[-11]+b[-10]+b[-9]+b[-8]+b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'hello world'
>>> 
>>> c="Apple , Banana"
>>> c[-6]+c[-5]+c[-4]+c[-3]+c[-2]+c[-1]
'Banana'
>>> c[-14]+c[-13]+c[-12]+c[-11]+c[-10]
'Apple'
>>> c[-14]+c[-13]+c[-12]+c[-11]+c[-10]+c[-9]+c[-8]+c[-7]+c[-6]+c[-5]+c[-4]+c[-3]+c[-2]+c[-1]
'Apple , Banana'
