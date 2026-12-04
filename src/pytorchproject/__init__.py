from .musicdataset import MusicDataset


def main() -> None:
    tinySOLDataset = MusicDataset('data/training_samples/TinySOL/TinySOL_metadata.csv', 'data/training_samples/TinySOL')
    print(f"Dataset size: {len(tinySOLDataset)}")
    print(f"First item: {tinySOLDataset[0]}")