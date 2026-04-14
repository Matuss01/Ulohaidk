from PIL import Image

pic = Image.new("RGB",(150, 150),"white")
a1=int(input("Zadaj xA1"))
a2=int(input("Zadaj xA2"))
b1=int(input("Zadaj xb1"))
b2=int(input("Zadaj yb2"))
pixel = pic.load()

if a1!=b1:
   a = (a2-b2)/(a1-b1)
   b = a2-a1*((a2-b2)/(a1-b1))
else:
   if a2<b2:
       for y in range(a2,b2 +1):
           if 0 <= a1<150 and 0 <= y<150:
               pic.putpixel((a1,y),(0,0,0))
   else:
       for y in range(a2,b2-1,-1):
           if 0 <= a1<150 and 0 <= y<150:
               pic.putpixel((a1,y),(0,0,0))

if a1!=b1:
    if abs(a1-b1)>abs(a2-b2):
        if a1<b1:
            rng = range(a1,b1+1)
        else:
            rng = range(a1,b1-1,-1)

        for x in rng:
            y = round(a*x+b)
            if 0 <= x<150 and 0 <= y<150:
                pic.putpixel((x,y), (0,0,0))
    else:
        if a2<b2:
            rng = range(a2,b2 +1)
        else:
            rng = range(a2,b2-1,-1)

        for y in rng:
            x = round((y-b)/a)
            if 0 <= x<150 and 0 <= y<150:
                pic.putpixel((x,y), (0,0,0))

pic.show()