#take marks as input from user
print("enter marks obtained in 4 subjects:")
math =int(input("maths:"))
english=int(input("english:"))
science=int(input("science:"))
urdu= int(input("urdu:"))
# lets calculate the percentage of marks
sum=math+english+science+urdu
print("sum of maths,english,science and urdu")
perc= (sum/400)*100
print(end="percentage mark= ")