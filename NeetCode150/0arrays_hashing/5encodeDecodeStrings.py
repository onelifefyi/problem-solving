# https://leetcode.com/problems/encode-and-decode-strings/

# Approach:
# 


class Codec:
    def encode(self, strs: list[str]) -> str:
        """Encodes a list of strings to a single string.
        """
        pass

    def decode(self, s: str) -> list[str]:
        """Decodes a single string to a list of strings.
        """
        pass

if __name__ == '__main__':
    codec = Codec()
    dummy_input = ["Hello", "World"]
    encoded = codec.encode(dummy_input)
    print(f"Encoded: {encoded}")
    decoded = codec.decode(encoded)
    print(f"Decoded: {decoded}")
