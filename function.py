import java.util.Scanner

fun isLeap(year: Int): Boolean {
    // The logic: divisible by 4 AND (not divisible by 100 OR divisible by 400)
    return (year % 4 == 0) && (year % 100 != 0 || year % 400 == 0)
}

fun main(args: Array<String>) {
    val sc = Scanner(System.`in`)
    if (sc.hasNextInt()) {
        val year = sc.nextInt()
        println(isLeap(year).toString().capitalize())
    }
}
