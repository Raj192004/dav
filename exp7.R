# Load dataset
data <- mtcars

data$mpg[1] <- NA
data$wt[2] <- NA
# Check Missing Values

print("Missing Values in each column:")
print(colSums(is.na(data)))

data <- na.omit(data)

print("Summary of dataset:")
summary(data)

plot(data$wt, data$mpg,
     main = "Weight vs MPG",
     xlab = "Weight",
     ylab = "MPG",
     col = "blue",
     pch = 19)

hist(data$mpg,
     main = "Histogram of MPG",
     xlab = "MPG",
     col = "lightgreen",
     border = "black")

boxplot(data$mpg,
        main = "Boxplot of MPG",
        col = "orange")