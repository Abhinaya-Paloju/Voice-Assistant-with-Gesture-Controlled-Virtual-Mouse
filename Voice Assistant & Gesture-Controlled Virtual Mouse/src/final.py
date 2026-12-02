import java.util.*;

public class TestClass {

    // Directions: N, NE, E, SE, S, SW, W, NW
    static int[] dx = {-1, -1,  0, 1, 1,  1,  0, -1};
    static int[] dy = { 0,  1,  1, 1, 0, -1, -1, -1};

    static int countOccurrence(int n, String[] grid, String word) {
        int count = 0;
        int len = word.length();

        for (int x = 0; x < n; x++) {
            for (int y = 0; y < n; y++) {
                // Check all 8 directions from (x, y)
                for (int dir = 0; dir < 8; dir++) {
                    int k, newX = x, newY = y;

                    for (k = 0; k < len; k++) {
                        if (newX < 0 || newX >= n || newY < 0 || newY >= n)
                            break;
                        if (grid[newX].charAt(newY) != word.charAt(k))
                            break;

                        newX += dx[dir];
                        newY += dy[dir];
                    }

                    if (k == len)
                        count++;
                }
            }
        }

        return count;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int n = Integer.parseInt(sc.nextLine());
        String[] grid = new String[n];
        for (int i = 0; i < n; i++) {
            grid[i] = sc.nextLine();
        }
        String word = sc.nextLine();

        System.out.println(countOccurrence(n, grid, word));
    }
}