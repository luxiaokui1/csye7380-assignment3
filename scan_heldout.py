# Pre-check (not part of the notebook): AUROC of the reconstruction-error detector for each held-out digit.
import sys, torch, torch.nn as nn, torch.nn.functional as F, numpy as np
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms
from sklearn.metrics import roc_auc_score
held = int(sys.argv[1]); latent = int(sys.argv[2])
torch.set_num_threads(4)
tf = transforms.ToTensor()
tr = datasets.MNIST('./data', train=True, download=True, transform=tf)
te = datasets.MNIST('./data', train=False, download=True, transform=tf)
class VAE(nn.Module):
    def __init__(s, latent_dim=2, hidden_dim=400):
        super().__init__()
        s.fc1 = nn.Linear(784, hidden_dim); s.fc_mu = nn.Linear(hidden_dim, latent_dim); s.fc_logvar = nn.Linear(hidden_dim, latent_dim)
        s.fc2 = nn.Linear(latent_dim, hidden_dim); s.fc3 = nn.Linear(hidden_dim, 784)
    def encode(s, x):
        h = F.relu(s.fc1(x.view(-1, 784))); return s.fc_mu(h), s.fc_logvar(h)
    def reparameterize(s, mu, logvar): return mu + torch.exp(0.5 * logvar) * torch.randn_like(mu)
    def decode(s, z): return torch.sigmoid(s.fc3(F.relu(s.fc2(z))))
    def forward(s, x):
        mu, logvar = s.encode(x); return s.decode(s.reparameterize(mu, logvar)), mu, logvar
torch.manual_seed(42)
idx = np.where(tr.targets.numpy() != held)[0]
m = VAE(latent); opt = torch.optim.Adam(m.parameters(), lr=1e-3)
dl = DataLoader(Subset(tr, idx), batch_size=128, shuffle=True)
for ep in range(10):
    for x, _ in dl:
        xr, mu, lv = m(x)
        loss = F.binary_cross_entropy(xr, x.view(-1, 784), reduction='sum') - 0.5 * torch.sum(1 + lv - mu.pow(2) - lv.exp())
        opt.zero_grad(); loss.backward(); opt.step()
m.eval(); s = []; y = []
with torch.no_grad():
    for x, t in DataLoader(te, batch_size=1000):
        mu, _ = m.encode(x); xr = m.decode(mu)
        s.append(F.binary_cross_entropy(xr, x.view(-1, 784), reduction='none').sum(1).numpy()); y.append(t.numpy())
s = np.concatenate(s); y = np.concatenate(y)
print(f"held={held} latent={latent} auroc={roc_auc_score(y == held, s):.4f} mean_seen={s[y != held].mean():.1f} mean_held={s[y == held].mean():.1f}", flush=True)
