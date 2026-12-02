import os

REVIEW = (
    "One star. Sleep ships with a forced eight-hour downtime and no skip "
    "button, and if you miss the window the whole day runs on corrupted files."
)

os.makedirs("/output", exist_ok=True)
fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
try:
    os.write(fd, REVIEW.strip().encode("utf-8"))
finally:
    os.close(fd)
