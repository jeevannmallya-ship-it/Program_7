
public class Calculator {

    static int add(int a, int b) {
        return a + b;
    }

    static int subtract(int a, int b) {
        return a - b;
    }

    static int multiply(int a, int b) {
        return a * b;
    }

    public static void main(String[] args) {

        System.out.println("Student Calculator Application");

        System.out.println("Addition: " + add(20, 20));
        System.out.println("Subtraction: " + subtract(20, 10));
        System.out.println("Multiplication: " + multiply(5, 4));

        System.out.println("\nExecuting Automated Test...\n");

        if (add(20, 20) == 40)
            System.out.println("Addition Test Passed");

        if (subtract(20, 10) == 10)
            System.out.println("Subtraction Test Passed");

        if (multiply(6, 7) == 42)
            System.out.println("Multiplication Test Passed");
    }
}
