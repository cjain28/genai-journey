def trim(history, n):
        system = [m for m in history if m["role"] == "system"]
        rest = [m for m in history if m["role"] != "system"]

        return system + rest[-n:]

h = [{"role": "system", "content": "be brief"}] + [
    {"role": "user" if i % 2 else "assistant", "content": f"msg {i}"} for i in range(1, 7)
]
print([m["content"] for m in trim(h, 3)])