# 02 폴더에서 실행합니다. results/means.csv는 다시 실행하면 갱신됩니다.

# 07 · Mac ② • 패키지 설치 확인하기
1 + 1

# 11 · 실습 폴더 • 파일 위치부터 확인하기
file.exists("proteins.csv")

# 15 · 작업 폴더가 맞는지 검사하기
getwd()
list.files()
file.exists("proteins.csv")

# 19 · 패키지와 함수의 관계
base::mean(c(4, 5, 6, 5))
packageVersion("stats")

# 20 · 괄호 하나가 평균을 바꿉니다
4 + 5 + 6 + 5 / 4
(4 + 5 + 6 + 5) / 4
5 * 4
2 ^ 3

# 21 · 계산 결과에 이름 붙이기
total_a <- 4 + 5 + 6 + 5
n_a <- 4
avg_a <- total_a / n_a
avg_a

# 22 · 다시 읽을 수 있는 코드 쓰기
# 가상 시료 수
n_test <- 4
n_test <- n_test + 1
n_test
n_a

# 23 · 숫자 5와 문자 5 구별하기
class(5)
class("5")
class(TRUE)
class("S01")

# 24 · 여러 값을 벡터 하나로 묶기
a <- c(4, 5, 6, 5)
b <- c(6, 7, 8, 7)
sig <- c(a, b)
sig
length(sig)

# 27 · 시료와 집단 이름을 같은 순서로 만들기
ids <- paste0("S0", 1:8)
grp <- rep(c("A", "B"), each = 4)
ids
grp

# 28 · 위치로 원하는 값 꺼내기
sig[1]
sig[5]
sig[c(1, 5)]
sig[2:4]
a[-1]

# 29 · 벡터 전체에 계산 적용하기
centered <- sig - 5
centered
a * 2
sig[1]

# 30 · 함수로 합과 평균 구하기
sum(a)
sum(a) / length(a)
mean(a)
mean(b)
median(a)

# 31 · 인수로 함수의 동작 바꾸기
sort(a)
sort(a, decreasing = TRUE)
round(20 / 3, digits = 2)
a

# 33 · 비교식으로 질문 만들기
is_a <- grp == "A"
is_a
sig >= 6
sum(sig >= 6)

# 34 · 참인 위치만 골라 시료 찾기
keep <- is_a & (sig >= 5)
ids[keep]
sig[keep]
ids[!is_a]
ids[sig < 5 | sig > 7]

# 35 · 숫자 사이에 문자가 섞이면
mixed <- c(4, "5", 6)
mixed
class(mixed)
clean <- as.numeric(mixed)
mean(clean)

# 36 · 결측값 NA와 숫자 0 구별하기
x <- c(4, NA, 6)
is.na(x)
mean(x)
mean(x, na.rm = TRUE)
mean(c(4, 0, 6))

# 37 · 결측이 있어도 조건에 맞게 고르기
x >= 5
observed <- !is.na(x)
sum(observed)
x[observed & x >= 5]

# 38 · 집단을 범주형 자료로 표현하기
group_f <- factor(grp,
                  levels = c("A", "B"))
levels(group_f)
table(group_f)

# 39 · 행렬로 여러 단백질 신호 묶기
m <- matrix(1:6, nrow = 2,
            byrow = TRUE)
m
m[2, 3]
m[1, ]

# 40 · 데이터 프레임에 시료 정보 모으기
samples <- data.frame(sample = ids,
                      group = group_f,
                      signal = sig)
dim(samples)
head(samples, 2)

# 41 · 표에서 열과 행 선택하기
samples$signal
samples[5, ]
samples[5, "signal"]
cols <- c("sample", "signal")
samples[samples$signal >= 7, cols]

# 42 · 서로 다른 결과를 리스트에 보관하기
result <- list(data = samples,
               avg = mean(sig))
names(result)
result$avg
result[[2]]

# 43 · 조건에 따라 다른 안내 출력하기
if (any(is.na(x))) {
  print("결측 확인")
} else {
  print("결측 없음")
}

# 44 · 반복문으로 집단별 평균 출력하기
for (g in c("A", "B")) {
  values <- sig[grp == g]
  print(paste(g, mean(values)))
}

# 45 · 평균 차이를 구하는 함수 만들기
mean_diff <- function(ref, test) {
  mean(test) - mean(ref)
}
mean_diff(a, b)
mean_diff(b, a)

# 46 · 직접 해 보기 • B군의 높은 신호 찾기
is_b <- samples$group == "B"
cutoff <- mean(samples$signal[is_b])
cutoff
high <- samples$signal >= cutoff
samples[is_b & high, ]

# 47 · CSV ① • 파일을 표로 읽기
d <- read.csv("proteins.csv")
dim(d)

# 49 · CSV ③ • 자료형부터 점검하기
names(d)
head(d, 3)
str(d)
is.numeric(d$signal)

# 51 · 분석 전 점검 ① • 시료가 중복됐나요?
table(d$group, useNA = "ifany")
sum(duplicated(d$sample))
sum(is.na(d$sample))

# 52 · 분석 전 점검 ② • 집단별 결측 세기
tapply(is.na(d$signal), d$group, sum)
test <- d
test$signal[test$sample == "S06"] <- NA
tapply(is.na(test$signal), test$group, sum)

# 54 · 분석 계획대로 세 가지 요약값 계산하기
avg <- aggregate(signal ~ group, d, mean)
avg
aggregate(signal ~ group, d, median)
aggregate(signal ~ group, d, sd)

# 55 · 평균 차이의 방향 정하기
va <- d$signal[d$group == "A"]
vb <- d$signal[d$group == "B"]
mean(vb) - mean(va)
mean(va) - mean(vb)

# 56 · 시각화 ① • 시료 하나를 점 하나로
stripchart(signal ~ group, data = d,
           vertical = TRUE,
           method = "stack",
           pch = 19, ylab = "Signal")

# 58 · 결과 저장 • 원본과 요약표 구분하기
if (!dir.exists("results")) {
  dir.create("results")
}
out <- "results/means.csv"
write.csv(avg, out, row.names = FALSE)
read.csv(out)

# 59 · 재현성 점검 • 처음부터 다시 실행하기
dim(d)
avg
file.exists("results/means.csv")
sessionInfo()

# 60 · 최종 과제 • 새 기준으로 표를 다시 읽기
keep6 <- d$signal >= 6
d[keep6, c("sample", "group")]
tapply(keep6, d$group, sum)
tapply(d$signal > 6, d$group, sum)
