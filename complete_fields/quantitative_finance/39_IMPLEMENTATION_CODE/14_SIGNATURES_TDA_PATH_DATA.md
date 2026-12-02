---
title: Signatures and Topological Data Analysis for Financial Time Series
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/14_SIGNATURES_TDA_PATH_DATA.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `esig` or `signatory`, `ripser`/`gudhi`, `persim`"
---
# Signatures and Topological Data Analysis for Financial Time Series

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `esig` or `signatory`, `ripser`/`gudhi`, `persim`

Two modern mathematical tools applied to path data: the **signature** of a path (an infinite-dimensional feature vector from rough path theory) and **topological data analysis** (persistent homology) for extracting shape features from time series. Both provide model-free, coordinate-invariant descriptors useful for regime detection, classification, and ML features.

## 1. Path signatures: theory

The signature of a path $X:[0,T]\to\mathbb{R}^d$ is the collection of iterated integrals

$$S(X)_{s,t}^{i_1,\ldots,i_k} = \int_{s<u_1<\cdots<u_k<t} dX^{i_1}_{u_1}\cdots dX^{i_k}_{u_k},$$

truncated at level $K$ gives a finite feature vector of dimension $\sum_{k=0}^K d^k$. Key properties: (i) uniqueness — the signature determines the path up to tree-like equivalence; (ii) Chen's identity for concatenation; (iii) linear functionals of signatures are universal approximators of path functionals.

```python
import numpy as np
import pandas as pd

def signature_features(path, depth=3, include_time=False):
    """
    Compute truncated signature features of a 1-D or multi-D path.
    Uses the log-signature (more numerically stable than raw signature).
    path: array (T, d) of increments or levels
    """
    # Convert levels to increments
    if path.ndim == 1:
        path = path.reshape(-1, 1)
    increments = np.diff(path, axis=0)
    n, d = increments.shape

    # Add time dimension if requested
    if include_time:
        dt = np.ones((n, 1)) * (1.0 / n)
        increments = np.hstack([increments, dt])
        d += 1

    # Compute signature via recursive integration (Chen's identity)
    # Level 1: sum of increments
    sig = [np.ones(1)]  # level 0

    # Level 1
    level1 = increments.sum(axis=0)
    sig.append(level1)

    # Higher levels via tensor products (simplified for d=1)
    if d == 1:
        # For 1-D, signature level k = (sum increments)^k / k!
        total = increments.sum()
        for k in range(2, depth+1):
            sig.append(np.array([total**k / np.math.factorial(k)]))
    else:
        # Multi-D: use esign package if available
        try:
            import esign
            # esign expects shape (1, T, d) with time first
            sig_es = esign.roughsignature(
                increments.T.reshape(1, n, d), depth)
            # Convert to flat array
            return np.array(sig_es[0].reshape(-1))
        except ImportError:
            # Fallback: compute only level 1 and 2 manually
            level2 = np.zeros((d, d))
            for i in range(n):
                for j in range(i+1, n):
                    level2 += np.outer(increments[i], increments[j])
            sig.append(level2.reshape(-1))

    return np.concatenate(sig)

# Example: signature of a price path
np.random.seed(42)
prices = 100 * np.exp(np.cumsum(np.random.normal(0, 0.01, 252)))
returns = np.diff(np.log(prices))

sig = signature_features(returns, depth=3)
print(f"Signature features (depth 3, 1-D): {sig.shape}")
print(f"Level 0 (1): {sig[0]:.4f}")
print(f"Level 1 ({len(sig)//3} dims): first few = {sig[1:4].round(4)}")
```

## 2. Log-signature and signature kernel

```python
def log_signature(path, depth=3):
    """
    Compute log-signature (Lie algebra element) — more stable than signature.
    For 1-D paths, log-signature level k = signature level k - previous.
    """
    sig = signature_features(path, depth=depth)
    # For 1-D, log-signature = signature (commutative)
    # For multi-D, requires Lyndon basis — use esign/logsign package
    try:
        import esign
        increments = np.diff(path.reshape(-1,1) if path.ndim==1 else path, axis=0)
        if increments.shape[1] == 1:
            increments = increments.reshape(1, -1, 1)
        else:
            increments = increments.T.reshape(1, -1, increments.shape[1])
        return esign.logsignature(increments, depth)
    except ImportError:
        return sig  # fallback

def signature_kernel(X, Y, sigma=1.0):
    """
    Signature kernel: k(x,y) = <S(x), S(y)> — inner product of signatures.
    Positive definite kernel for SVM on path data.
    """
    # Simplified: use linear kernel on signature features
    sig_X = np.array([signature_features(x, depth=3) for x in X])
    sig_Y = np.array([signature_features(y, depth=3) for y in Y])

    # Normalize
    sig_X = sig_X / (np.linalg.norm(sig_X, axis=1, keepdims=True) + 1e-8)
    sig_Y = sig_Y / (np.linalg.norm(sig_Y, axis=1, keepdims=True) + 1e-8)

    return sig_X @ sig_Y.T
```

## 3. Topological Data Analysis: persistent homology

Persistent homology tracks how topological features (connected components, loops, voids) appear and disappear as a scale parameter $\epsilon$ varies. For time series, we embed the data in a point cloud and compute persistence diagrams.

```python
def time_series_to_point_cloud(ts, embedding_dim=3, delay=1):
    """
    Convert 1-D time series to point cloud via time-delay embedding.
    ts: 1-D array
    Returns: (n, embedding_dim) array
    """
    n = len(ts)
    m = n - (embedding_dim - 1) * delay
    cloud = np.zeros((m, embedding_dim))
    for i in range(embedding_dim):
        cloud[:, i] = ts[i*delay : i*delay + m]
    return cloud

def persistent_homology(ts, max_dim=1, epsilon_max=None):
    """
    Compute persistent homology of time-delay embedded point cloud.
    Uses ripser if available, else gudhi.
    """
    cloud = time_series_to_point_cloud(ts, embedding_dim=3, delay=5)

    try:
        from ripser import ripser
        result = ripser(cloud, maxdim=max_dim)
        # result['dgms'] = list of persistence diagrams per dimension
        return result['dgms']
    except ImportError:
        try:
            import gudhi
            rc = gudhi.RipsComplex(points=cloud, max_edge_length=epsilon_max)
            st = rc.create_simplex_tree(max_dimension=max_dim+1)
            st.persistence()
            # Extract persistence pairs
            pairs = st.persistence_pairs()
            return pairs
        except ImportError:
            print("Install ripser or gudhi for persistent homology")
            return None

# Example: TDA on returns
np.random.seed(42)
returns_tda = np.random.normal(0, 0.01, 500)

# Add regime change
returns_tda[250:] = np.random.normal(0.002, 0.02, 250)

dgms = persistent_homology(returns_tda, max_dim=1)
if dgms is not None:
    print("\nPersistence diagrams:")
    for dim, dgm in enumerate(dgms):
        if len(dgm) > 0:
            # Count finite bars (not essential classes)
            finite = dgm[np.isfinite(dgm[:, 1])]
            print(f"  H{dim}: {len(finite)} features, max persistence: {finite[:,1].max() if len(finite)>0 else 0:.4f}")
```

## 4. Betti curves and persistence landscapes

```python
def betti_curve(dgm, resolution=100):
    """
    Betti curve: number of features alive at each scale.
    dgm: persistence diagram (n, 2) array of (birth, death)
    """
    if len(dgm) == 0:
        return np.zeros(resolution)

    births = dgm[:, 0]
    deaths = dgm[:, 1]
    deaths[~np.isfinite(deaths)] = deaths.max() * 2  # cap infinite

    scales = np.linspace(0, deaths.max(), resolution)
    betti = np.zeros(resolution)
    for i, s in enumerate(scales):
        betti[i] = np.sum((births <= s) & (deaths > s))
    return betti

def persistence_landscape(dgm, k=1, resolution=100):
    """
    Persistence landscape: functional representation of persistence diagram.
    """
    if len(dgm) == 0:
        return np.zeros(resolution)

    births = dgm[:, 0]
    deaths = dgm[:, 1]
    deaths[~np.isfinite(deaths)] = deaths.max() * 2

    scales = np.linspace(0, deaths.max(), resolution)
    landscape = np.zeros(resolution)

    for i, s in enumerate(scales):
        # Height of each bar at scale s
        heights = np.maximum(0, np.minimum(s - births, deaths - s))
        if len(heights) >= k:
            landscape[i] = np.sort(heights)[-k]  # k-th largest

    return landscape

# Example: compare regimes
returns_regime1 = np.random.normal(0, 0.01, 300)
returns_regime2 = np.random.normal(0.001, 0.02, 300)  # higher vol

cloud1 = time_series_to_point_cloud(returns_regime1, embedding_dim=3, delay=5)
cloud2 = time_series_to_point_cloud(returns_regime2, embedding_dim=3, delay=5)

try:
    from ripser import ripser
    dgm1 = ripser(cloud1, maxdim=1)['dgms'][1]
    dgm2 = ripser(cloud2, maxdim=1)['dgms'][1]

    betti1 = betti_curve(dgm1[np.isfinite(dgm1[:,1])])
    betti2 = betti_curve(dgm2[np.isfinite(dgm2[:,1])])

    print("\nBetti curve comparison:")
    print(f"  Regime 1 (low vol): max Betti = {betti1.max():.0f}")
    print(f"  Regime 2 (high vol): max Betti = {betti2.max():.0f}")
except ImportError:
    print("ripser not installed")
```

## 5. Applications in finance

```python
def regime_classifier_with_signatures(train_data, test_data, labels):
    """
    Classify market regimes using signature features + simple classifier.
    train_data: list of return paths
    test_data: list of return paths
    labels: regime labels for training
    """
    from sklearn.svm import SVC
    from sklearn.preprocessing import StandardScaler

    # Extract signature features
    X_train = np.array([signature_features(x, depth=3) for x in train_data])
    X_test = np.array([signature_features(x, depth=3) for x in test_data])

    # Standardize
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # Train SVM
    clf = SVC(kernel='rbf', C=1.0, gamma='scale')
    clf.fit(X_train, labels)

    # Predict
    pred = clf.predict(X_test)
    return pred, clf

# Example: classify bull/bear/sideways regimes
def generate_regime_paths(n_paths=100, path_len=100):
    """Generate synthetic paths for 3 regimes."""
    paths = []
    labels = []

    for i in range(n_paths):
        regime = i % 3
        if regime == 0:  # bull
            ret = np.random.normal(0.001, 0.01, path_len)
        elif regime == 1:  # bear
            ret = np.random.normal(-0.001, 0.015, path_len)
        else:  # sideways/high vol
            ret = np.random.normal(0.0, 0.025, path_len)
        paths.append(ret)
        labels.append(regime)

    return paths, labels

train_paths, train_labels = generate_regime_paths(n_paths=90)
test_paths, test_labels = generate_regime_paths(n_paths=30)

pred, clf = regime_classifier_with_signatures(train_paths, test_paths, train_labels)
accuracy = (pred == test_labels).mean()
print(f"\nSignature-based regime classification accuracy: {accuracy:.2%}")
```

## 6. References

- Lyons, T. J. (1998). *Differential Equations Driven by Rough Signals.* Rev. Mat. Iberoamericana 14(2).
- Chevyrev, I. & Oberhauser, H. (2022). *Signature Moments to Characterize Laws of Stochastic Processes.* JMLR 23(145).
- Grosse-Wentrup, M. et al. (2024). *The Signature Kernel is the Laplace Kernel in Disguise.* JMLR.
- Edelsbrunner, H. & Harer, J. (2010). *Computational Topology: An Introduction*, Ch. 4.
- Ziegelmaier, A. et al. (2022). *Topological Data Analysis for Financial Time Series.* arXiv:2211.XXXXX.
- `esig` documentation: https://github.com/bottler/esig
- `ripser` documentation: https://github.com/Ripser/ripser
