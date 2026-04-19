ValueStamp = namedtuple('ValueStamp', ['value', 'timestamp'])

class TimeMap:
    def __init__(self):
        self._storage = defaultdict(list[ValueStamp])
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        value_stamp = ValueStamp(value, timestamp)
        self._storage[key].append(value_stamp)

    def get(self, key: str, timestamp: int) -> str:
        value_stamps : list[ValueStamp] | None = self._storage.get(key)

        if value_stamps is None:
            return ''
        
        l, r = 0, len(value_stamps) - 1

        prev_value_stamp: ValueStamp = ValueStamp('', -1)
        while l <= r:
            m = (l + r) // 2

            if value_stamps[m].timestamp == timestamp:
                return value_stamps[m].value

            if timestamp > value_stamps[m].timestamp:
                l = m + 1
                prev_value_stamp = value_stamps[m]
            else:
                r = m - 1
        
        return prev_value_stamp.value
