; ModuleID = 'dslmodule'
source_filename = "dsl_source.dsl"
target triple = "x86_64-pc-linux-gnu"

@fmt = private unnamed_addr constant [4 x i8] c"%d\0A\00", align 1

declare i32 @printf(i8* nocapture, ...) #1

define i32 @main() #0 {
entry:
  %var_a = alloca i32, align 4
  store i32 5, i32* %var_a, align 4
  %var_b = alloca i32, align 4
  store i32 10, i32* %var_b, align 4
  %var_c = alloca i32, align 4
  store i32 3, i32* %var_c, align 4
  %var_sum = alloca i32, align 4
  %t1 = load i32, i32* %var_a, align 4
  %t2 = load i32, i32* %var_b, align 4
  %t3 = add i32 %t1, %t2
  store i32 %t3, i32* %var_sum, align 4
  %var_diff = alloca i32, align 4
  %t4 = load i32, i32* %var_b, align 4
  %t5 = load i32, i32* %var_a, align 4
  %t6 = sub i32 %t4, %t5
  store i32 %t6, i32* %var_diff, align 4
  %var_prod = alloca i32, align 4
  %t7 = load i32, i32* %var_a, align 4
  %t8 = load i32, i32* %var_c, align 4
  %t9 = mul i32 %t7, %t8
  store i32 %t9, i32* %var_prod, align 4
  %var_mixed = alloca i32, align 4
  %t10 = load i32, i32* %var_a, align 4
  %t11 = load i32, i32* %var_b, align 4
  %t12 = load i32, i32* %var_c, align 4
  %t13 = mul i32 %t11, %t12
  %t14 = add i32 %t10, %t13
  store i32 %t14, i32* %var_mixed, align 4
  %t15 = load i32, i32* %var_sum, align 4
  %t16 = getelementptr inbounds [4 x i8], [4 x i8]* @fmt, i32 0, i32 0
  call i32 (i8*, ...) @printf(i8* %t16, i32 %t15)
  %t17 = load i32, i32* %var_diff, align 4
  %t18 = getelementptr inbounds [4 x i8], [4 x i8]* @fmt, i32 0, i32 0
  call i32 (i8*, ...) @printf(i8* %t18, i32 %t17)
  %t19 = load i32, i32* %var_prod, align 4
  %t20 = getelementptr inbounds [4 x i8], [4 x i8]* @fmt, i32 0, i32 0
  call i32 (i8*, ...) @printf(i8* %t20, i32 %t19)
  %t21 = load i32, i32* %var_mixed, align 4
  %t22 = getelementptr inbounds [4 x i8], [4 x i8]* @fmt, i32 0, i32 0
  call i32 (i8*, ...) @printf(i8* %t22, i32 %t21)
  ret i32 0
}

attributes #0 = { noinline nounwind optnone }
attributes #1 = { nounwind }