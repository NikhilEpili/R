#R Program to Create a Data Frame of 5 Employees and Display Their Details
emp <- data.frame(
  Emp_ID = c(101, 102, 103, 104, 105),
  Name = c("Rahul", "Amit", "Priya", "Sneha", "Rohan"),
  Age = c(25, 28, 24, 30, 27),
  Department = c("IT", "HR", "Sales", "IT", "Finance"),
  Salary = c(30000, 35000, 28000, 40000, 32000)
)
print(emp)

#R Program to Create a List of Heterogeneous Data
my_list <- list(
  Name = c("Rahul", "Amit", "Priya"),
  Marks = c(85, 90, 78),
  Passed = c(TRUE, TRUE, FALSE)
)
print(my_list)

#R Program to Create a Bell Curve of a Random Normal Distribution
data <- rnorm(1000, mean = 0, sd = 1)
hist(data, probability = TRUE,
     main = "Bell Curve of Normal Distribution",
     xlab = "Values",
     col = "lightblue",
     border = "black")
lines(density(data), col = "red", lwd = 2)

#R Program to Create a Simple Bar Plot of Five Subjects Marks
subjects <- c("Maths", "Science", "English", "Computer", "History")
marks <- c(85, 90, 75, 95, 80)
barplot(marks,
        names.arg = subjects,
        main = "Marks in Five Subjects",
        xlab = "Subjects",
        ylab = "Marks",
        col = "skyblue")

#R Program to Create Matrices with Labels and Fill by Rows and Columns
m1 <- matrix(1:20, nrow=5, ncol=4)
print("5 x 4 Matrix:")
print(m1)
m2 <- matrix(1:9, nrow=3, ncol=3, byrow=TRUE,
             dimnames=list(c("R1","R2","R3"),
                           c("C1","C2","C3")))
print("3 x 3 Matrix (By Rows):")
print(m2)
m3 <- matrix(1:4, nrow=2, ncol=2, byrow=FALSE,
             dimnames=list(c("A","B"), c("X","Y")))
print("2 x 2 Matrix (By Columns):")
print(m3)

#R Program to Create a Sequence and Calculate Mean and Sum
seq1 <- 20:50
print("Sequence from 20 to 50:")
print(seq1)
mean_val <- mean(20:60)
print("Mean of numbers from 20 to 60:")
print(mean_val)
sum_val <- sum(51:91)
print("Sum of numbers from 51 to 91:")
print(sum_val)




