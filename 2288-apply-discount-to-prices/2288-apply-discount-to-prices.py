class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        words = sentence.split()
        discount_factor = (100 - discount) / 100
        
        for i in range(len(words)):
            word = words[i]
            if word.startswith("$") and word[1:].isdigit():
                original_price = int(word[1:])
                discounted_price = original_price * discount_factor
                words[i] = f"${discounted_price:.2f}"  # Format to 2 decimal places
        
        return " ".join(words)