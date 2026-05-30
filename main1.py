from PIL import Image, ImageDraw, ImageFont




ASCII_CHARS = "@%#+=-:."


def text_to_ascii(text, font_path, font_size=50, output_width=80, scale=0.45):
   font = ImageFont.truetype(font_path, font_size)




   temp_img = Image.new("L", (1, 1), 255)
   temp_draw = ImageDraw.Draw(temp_img)




   bbox = temp_draw.textbbox((0, 0), text, font=font)




   text_width = bbox[2] - bbox[0]
   text_height = bbox[3] - bbox[1]

   img = Image.new("L", (text_width + 30, text_height + 30), 255)
   draw = ImageDraw.Draw(img)

   draw.text((15, 15), text, font=font, fill=0)

   new_width = output_width
   new_height = int(img.height / img.width * new_width * scale)

   if new_height < 1:
       new_height = 1

   img = img.resize((new_width, new_height))

   pixels = img.getdata()
   ascii_text = ""


   for i, pixel in enumerate(pixels):
       index = pixel * (len(ASCII_CHARS) - 1) // 255
       ascii_text += ASCII_CHARS[index]


       if (i + 1) % new_width == 0:
           ascii_text += "\n"
   return ascii_text

font_path = "C:/Windows/Fonts/malgun.ttf"
a = input("한글 입력 : ")


result = text_to_ascii(a, font_path)
print(result)









