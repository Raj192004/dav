# 2. Data analytics libraries in R
# # Install required packages (RUN ONCE)
!pip install rpy2
install.packages("dplyr")
install.packages("ggplot2")
install.packages("tidyr")
install.packages("data.table")

#1 dplyr
library(dplyr)

filtered_data <- mtcars %>% filter(mpg > 20)
print(filtered_data)

selected_data <- mtcars %>% select(mpg, hp)
print(selected_data)

mutated_data <- mtcars %>% mutate(wt_kg = wt * 453.592 / 1000)
print(mutated_data)

arranged_data <- mtcars %>% arrange(desc(mpg))
print(arranged_data)

summary_data <- mtcars %>% summarize(avg_mpg = mean(mpg))
print(summary_data)

grouped_data <- mtcars %>% group_by(cyl) %>% summarize(avg_mpg = mean(mpg))
print(grouped_data)

renamed_data <- mtcars %>% rename(miles_per_gallon = mpg)
print(renamed_data)

distinct_data <- mtcars %>% distinct(cyl, gear)
print(distinct_data)

sliced_data <- mtcars %>% slice(1:5)
print(sliced_data)

data1 <- mtcars[1:5, ]
data2 <- mtcars[6:10, ]
combined_data <- bind_rows(data1, data2)
print(combined_data)

df1 <- data.frame(id = 1:3, value1 = c("A", "B", "C"))
df2 <- data.frame(id = 2:4, value2 = c("X", "Y", "Z"))

joined_data <- inner_join(df1, df2, by = "id")
print(joined_data)

result <- mtcars %>%
  filter(mpg > 20) %>%
  group_by(cyl) %>%
  summarize(avg_hp = mean(hp))
print(result)

#2.ggplot
library(ggplot2)

ggplot(mtcars, aes(x = hp, y = mpg)) +
  geom_point(color = "blue") +
  labs(title = "Horsepower vs MPG",
       x = "Horsepower",
       y = "Miles per Gallon")

#3.tidyr
library(tidyr)
library(dplyr)

data <- data.frame(
  id = 1:3,
  year_2023 = c(10, 15, 20),
  year_2024 = c(25, 30, 35)
)

tidy_data <- data %>%
  pivot_longer(cols = starts_with("year"),
               names_to = "year",
               values_to = "value")

print(tidy_data)

#4.data table
library(data.table)

dt <- data.table(mtcars)

result <- dt[, .(mean_mpg = mean(mpg)), by = cyl]
print(result)
