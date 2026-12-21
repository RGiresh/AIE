def text_to_byte_ids(text: str) -> list[int]:
    '''converts a string to a list of byte ids'''
    return list(text.encode("utf-8"))


def byte_ids_to_text(byte_ids: list[int]) -> str:
    '''converts a list of byte ids to a string'''
    return bytes(byte_ids).decode("utf-8")


print(text_to_byte_ids("hi"))
print(text_to_byte_ids("🦄"))

print(byte_ids_to_text(text_to_byte_ids("hi")))
print(byte_ids_to_text(text_to_byte_ids("नाम"))) 