file_read = open(r'/Users/sachinahuja/project/projects.html/python/file handeling/codingal.txt','r')
print(r"File in read mode: ", file_read.read())
file_read.close()

file_write = open('/Users/sachinahuja/project/projects.html/python/file handeling/codingal.txt','w')
file_write.write("File in write mode")
file_write.write("Hi! I am Evyavan 10 yars old")
file_write.close()

file_append = open('/Users/sachinahuja/project/projects.html/python/file handeling/codingal.txt','a')
file_append.write("File in append mode")
file_append.write(r"\n I am a student of class 5th")
file_append.close()