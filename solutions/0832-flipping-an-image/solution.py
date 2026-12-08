class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        n = len(image)
        for row in image:
            left = 0
            right = n - 1
            while left < right:
                if row[left] == row[right]:
                    row[left] ^= 1  # Invert left element using XOR
                    row[right] ^= 1  # Invert right element using XOR
                # If values are different, swapping during flip
                # automatically gives us the inverted result
                # Move pointers toward center
                left += 1
                right -= 1
            # Handle middle element for odd-length rows
            # Middle element stays in place but needs inversion
            if left == right:
                row[left] ^= 1
        return image
