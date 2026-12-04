from torch.utils.data import Dataset
import pandas as pd
import torchaudio

class MusicDataset(Dataset):
    
    def __init__(self, annotation_file, data_dir):
        self.annotation_file = pd.read_csv(annotation_file)
        self.data_dir = data_dir

    def __len__(self):
        return len(self.annotation_file)

    def __getitem__(self, index):
        audio_path = self.annotation_file.iloc[index, 0]
        audio_path = f"{self.data_dir}/{audio_path}"
        label = self.annotation_file.iloc[index, 3]
        audio, sample_rate = torchaudio.load(audio_path)
        return audio, label