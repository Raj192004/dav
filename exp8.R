data <- iris
head(data)
str(data)
summary(data)
cor(data[,1:4])
plot(data$Sepal.Length, data$Sepal.Width,
main="Sepal Length vs Sepal Width",
xlab="Sepal Length",
ylab="Sepal Width",
col="blue")
pairs(data[,1:4],
main="Pairwise Relationship Between Variables")
install.packages("corrplot")
library(corrplot)
cor_matrix <- cor(data[,1:4])
corrplot(cor_matrix, method="color")