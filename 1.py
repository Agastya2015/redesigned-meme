file_read = open('Codingal.txt' , 'r')
print("File In Read Mode -")
print(file_read.read())
file_read.close()

file_write = open('Codingal.txt' , 'w')
file_write.write("File In Write Mode ....")
file_write.write("Hi! I Am Penguin. I am 1 yr Old")
file_write.close()

file_append = open('Codingal.txt' , 'a')
file_append.write("\n File in append mode ......")
file_append.write("Hi! I am Penguin. I am 1 yr Old")
file_append.close()