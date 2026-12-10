#GPA=Grade Point Average. (for float type)
Student1_GPA = 12.75;
Student2_GPA = 17.2;
Student3_GPA = 2.5;
Student4_GPA = 9.75;
Student5_GPA = 19.25;

print(type(Student1_GPA));
print(id(Student1_GPA));

print(type(Student2_GPA));
print(id(Student2_GPA));

print(type(Student3_GPA));
print(id(Student3_GPA));

print(type(Student4_GPA));
print(id(Student4_GPA));

print(type(Student5_GPA));
print(id(Student5_GPA));

# Homework on Complex Number Answers.
import math 
Question_1 = (3+4j);
Question_2 = (67j-2);
Question_3 = (23j*(-2j)+1);
Question_4 = (1j-89);
Question_5 = (23j-23j);
print(type(Question_1));
print(id(Question_1));

print(type(Question_2));
print(id(Question_2));

print(type(Question_3));
print(id(Question_3));

print(type(Question_4)); 
print(id(Question_4));

print(type(Question_5));
print(id(Question_5));

#Digikala User_Names And Passwords. (for String and Intiger Variables)
User_Name1 = 'Avesta';
User_Name2 = 'Mohammad';
User_Name3 = 'Milad';
User_Name4 = 'Ebrahim';
User_Name5 = 'Amir';
print(type(User_Name1));
print(id(User_Name1));

print(type(User_Name2));
print(id(User_Name2));

print(type(User_Name3));
print(id(User_Name3));

print(type(User_Name4));
print(id(User_Name4));

print(type(User_Name5 ));
print(id(User_Name5 ));

User1_Password = 1291939;
User2_Password = 16533253;
User3_Password = 1324;
User4_Password = 71528;
User5_Password = 384721331445;

print(type(User1_Password ));
print(id(User1_Password ));

print(type(User2_Password));
print(id(User2_Password));

print(type(User3_Password));
print(id(User3_Password));

print(type(User4_Password));
print(id(User4_Password));

print(type(User5_Password));
print(id(User5_Password));


#GPSA School Grade Point Average. (for list)
Students_Quantity = 7;
Students_Grades = [ 12.75 , 17.2 , 2.5 , 9.75 , 9.75 , 19.25 , 17.2 ];
Sum = Students_Grades[0] + Students_Grades[1] + Students_Grades[2] + Students_Grades[3] + Students_Grades[4] + Students_Grades[5] + Students_Grades[6];
Average = Sum//Students_Quantity ;
print(type(Students_Grades)); 
print(id(Students_Grades));

#week days Weather Temperture. (for tuple)

Week_Days_Temp = ( "Saturday" , "21" , "Sunday" , "24" , "Monday" , "18", 
                   "Tuesday" , "19" , "Wednesday" , "23" , "Thursday" ,
                   "26" , "Friday" , "22" ) ;

#print(Week_Days_Temp[0],Week_Days_Temp[1]
#      ,Week_Days_Temp[2],Week_Days_Temp[3]
 #     ,Week_Days_Temp[4],Week_Days_Temp[5]
  #    ,Week_Days_Temp[6],Week_Days_Temp[7]
   #   ,Week_Days_Temp[8],Week_Days_Temp[9]
    #  ,Week_Days_Temp[10],Week_Days_Temp[11]
     # ,Week_Days_Temp[12],Week_Days_Temp[13]);
print(type(Week_Days_Temp));
print(id(Week_Days_Temp));


#(for set) The names of all the high school students.

The_10th_Grade_Students = {19.3,18,14.4,20}

The_11th_Grade_Students = {12,12.5,9,9.99}

The_12th_Grade_Students = {20,19.5,17,20,17}

print(type(The_10th_Grade_Students));
print(id(The_10th_Grade_Students));

print(type(The_11th_Grade_Students));
print(id(The_11th_Grade_Students));

print(type(The_12th_Grade_Students));
print(id(The_12th_Grade_Students));
# (for dict)  Students Information
Student_1 = {
     "Name" : "avesta",
     "Age" : 21,
     "Gpa" : 16.75,
     "Is_Married" : False
}
Student_2 = {
     "Name" : "milad",
     "Age" : 20,
     "Gpa" : 11,
     "Is_Married" : True
}
Student_3 = {
     "Name" : "Neda",
     "Age": 21,
     "Gpa" : 19,
     "Is_Married" : None
}
print(type(Student_1));
print(id(Student_1));
print(type(Student_2));
print(id(Student_2));
print(type(Student_3));
print(id(Student_3));

# The Code That Print Number 0 to 100;
