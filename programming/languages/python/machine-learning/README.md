# 🤖 Machine Learning with Python

> Comprehensive guide to machine learning libraries, algorithms, and techniques in Python.

## 📋 Table of Contents

- [Introduction](#introduction)
- [Core Libraries](#core-libraries)
- [Data Preprocessing](#data-preprocessing)
- [Supervised Learning](#supervised-learning)
- [Unsupervised Learning](#unsupervised-learning)
- [Model Evaluation](#model-evaluation)
- [Deep Learning](#deep-learning)
- [Feature Engineering](#feature-engineering)
- [Model Deployment](#model-deployment)
- [AutoML](#automl)
- [Best Practices](#best-practices)
- [Resources](#resources)

## Introduction

Machine Learning (ML) in Python provides powerful tools and libraries for building predictive models, discovering patterns in data, and creating intelligent systems.

### Key Machine Learning Libraries

- **Scikit-learn**: General-purpose ML library
- **TensorFlow**: Deep learning framework
- **PyTorch**: Dynamic neural networks
- **XGBoost**: Gradient boosting
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing

## Core Libraries

### Scikit-learn

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.svm import SVC, SVR
from sklearn.metrics import accuracy_score, mean_squared_error, classification_report

class MLPipeline:
    def __init__(self):
        self.scaler = StandardScaler()
        self.models = {
            'classification': {
                'random_forest': RandomForestClassifier(n_estimators=100, random_state=42),
                'logistic_regression': LogisticRegression(random_state=42),
                'svm': SVC(random_state=42)
            },
            'regression': {
                'random_forest': RandomForestRegressor(n_estimators=100, random_state=42),
                'linear_regression': LinearRegression(),
                'gradient_boosting': GradientBoostingRegressor(random_state=42)
            }
        }
    
    def prepare_data(self, X, y, test_size=0.2):
        """Prepare data for training"""
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        return X_train_scaled, X_test_scaled, y_train, y_test
    
    def train_models(self, X_train, y_train, task_type='classification'):
        """Train multiple models"""
        trained_models = {}
        
        for name, model in self.models[task_type].items():
            model.fit(X_train, y_train)
            trained_models[name] = model
        
        return trained_models
    
    def evaluate_models(self, models, X_test, y_test, task_type='classification'):
        """Evaluate trained models"""
        results = {}
        
        for name, model in models.items():
            predictions = model.predict(X_test)
            
            if task_type == 'classification':
                score = accuracy_score(y_test, predictions)
                results[name] = {
                    'accuracy': score,
                    'report': classification_report(y_test, predictions)
                }
            else:
                score = mean_squared_error(y_test, predictions)
                results[name] = {
                    'mse': score,
                    'rmse': np.sqrt(score)
                }
        
        return results
    
    def cross_validate(self, model, X, y, cv=5):
        """Perform cross-validation"""
        scores = cross_val_score(model, X, y, cv=cv)
        return {
            'mean_score': scores.mean(),
            'std_score': scores.std(),
            'scores': scores
        }

# Example usage
pipeline = MLPipeline()

# Load data (example with iris dataset)
from sklearn.datasets import load_iris
data = load_iris()
X, y = data.data, data.target

# Prepare and train
X_train, X_test, y_train, y_test = pipeline.prepare_data(X, y)
models = pipeline.train_models(X_train, y_train, 'classification')
results = pipeline.evaluate_models(models, X_test, y_test, 'classification')

print("Model Performance:")
for name, metrics in results.items():
    print(f"{name}: {metrics['accuracy']:.3f}")
```

### Advanced Feature Engineering

```python
from sklearn.preprocessing import (
    StandardScaler, MinMaxScaler, RobustScaler,
    PolynomialFeatures, QuantileTransformer
)
from sklearn.feature_selection import (
    SelectKBest, f_classif, mutual_info_classif,
    RFE, SelectFromModel
)
from sklearn.decomposition import PCA, TruncatedSVD
from sklearn.manifold import TSNE

class FeatureEngineer:
    def __init__(self):
        self.scalers = {
            'standard': StandardScaler(),
            'minmax': MinMaxScaler(),
            'robust': RobustScaler(),
            'quantile': QuantileTransformer()
        }
        
        self.feature_selectors = {
            'univariate': SelectKBest(score_func=f_classif, k=10),
            'mutual_info': SelectKBest(score_func=mutual_info_classif, k=10),
            'rfe': RFE(RandomForestClassifier(n_estimators=100), n_features_to_select=10),
            'model_based': SelectFromModel(RandomForestClassifier(n_estimators=100))
        }
    
    def create_polynomial_features(self, X, degree=2):
        """Create polynomial features"""
        poly = PolynomialFeatures(degree=degree, include_bias=False)
        X_poly = poly.fit_transform(X)
        return X_poly, poly
    
    def scale_features(self, X_train, X_test, method='standard'):
        """Scale features using specified method"""
        scaler = self.scalers[method]
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        return X_train_scaled, X_test_scaled, scaler
    
    def select_features(self, X_train, y_train, X_test, method='univariate'):
        """Select best features"""
        selector = self.feature_selectors[method]
        X_train_selected = selector.fit_transform(X_train, y_train)
        X_test_selected = selector.transform(X_test)
        
        # Get selected feature names/indices
        if hasattr(selector, 'get_support'):
            selected_features = selector.get_support(indices=True)
        else:
            selected_features = None
        
        return X_train_selected, X_test_selected, selected_features
    
    def reduce_dimensions(self, X_train, X_test, method='pca', n_components=10):
        """Reduce dimensionality"""
        if method == 'pca':
            reducer = PCA(n_components=n_components)
        elif method == 'svd':
            reducer = TruncatedSVD(n_components=n_components)
        elif method == 'tsne':
            reducer = TSNE(n_components=min(n_components, 3))
        
        X_train_reduced = reducer.fit_transform(X_train)
        X_test_reduced = reducer.transform(X_test) if method != 'tsne' else reducer.fit_transform(X_test)
        
        return X_train_reduced, X_test_reduced, reducer
    
    def create_interaction_features(self, X, feature_names):
        """Create interaction features"""
        interaction_features = []
        feature_names_new = list(feature_names)
        
        for i in range(X.shape[1]):
            for j in range(i+1, X.shape[1]):
                interaction = X[:, i] * X[:, j]
                interaction_features.append(interaction)
                feature_names_new.append(f"{feature_names[i]}_x_{feature_names[j]}")
        
        if interaction_features:
            X_interactions = np.column_stack([X] + interaction_features)
        else:
            X_interactions = X
        
        return X_interactions, feature_names_new
    
    def handle_missing_values(self, X, strategy='mean'):
        """Handle missing values"""
        from sklearn.impute import SimpleImputer, KNNImputer
        
        if strategy in ['mean', 'median', 'most_frequent']:
            imputer = SimpleImputer(strategy=strategy)
        elif strategy == 'knn':
            imputer = KNNImputer(n_neighbors=5)
        
        X_imputed = imputer.fit_transform(X)
        return X_imputed, imputer

# Example usage
engineer = FeatureEngineer()

# Create polynomial features
X_poly, poly_transformer = engineer.create_polynomial_features(X_train, degree=2)

# Select best features
X_train_selected, X_test_selected, selected_idx = engineer.select_features(
    X_train, y_train, X_test, method='mutual_info'
)

# Reduce dimensions
X_train_pca, X_test_pca, pca = engineer.reduce_dimensions(
    X_train, X_test, method='pca', n_components=5
)
```

## Supervised Learning

### Classification Algorithms

```python
from sklearn.ensemble import (
    RandomForestClassifier, AdaBoostClassifier, 
    GradientBoostingClassifier, VotingClassifier
)
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
import xgboost as xgb
import lightgbm as lgb

class AdvancedClassifiers:
    def __init__(self):
        self.models = {
            'random_forest': RandomForestClassifier(
                n_estimators=100, 
                max_depth=10, 
                random_state=42
            ),
            'xgboost': xgb.XGBClassifier(
                n_estimators=100,
                max_depth=6,
                learning_rate=0.1,
                random_state=42
            ),
            'lightgbm': lgb.LGBMClassifier(
                n_estimators=100,
                max_depth=6,
                learning_rate=0.1,
                random_state=42
            ),
            'gradient_boosting': GradientBoostingClassifier(
                n_estimators=100,
                learning_rate=0.1,
                max_depth=3,
                random_state=42
            ),
            'ada_boost': AdaBoostClassifier(
                n_estimators=100,
                learning_rate=1.0,
                random_state=42
            )
        }
    
    def create_ensemble(self, models_to_ensemble):
        """Create voting ensemble"""
        estimators = [(name, model) for name, model in models_to_ensemble.items()]
        
        # Hard voting
        hard_voting = VotingClassifier(
            estimators=estimators,
            voting='hard'
        )
        
        # Soft voting
        soft_voting = VotingClassifier(
            estimators=estimators,
            voting='soft'
        )
        
        return hard_voting, soft_voting
    
    def hyperparameter_tuning(self, model, param_grid, X_train, y_train):
        """Perform hyperparameter tuning"""
        from sklearn.model_selection import GridSearchCV, RandomizedSearchCV
        
        # Grid search
        grid_search = GridSearchCV(
            model, 
            param_grid, 
            cv=5, 
            scoring='accuracy',
            n_jobs=-1
        )
        
        grid_search.fit(X_train, y_train)
        
        return grid_search.best_estimator_, grid_search.best_params_
    
    def train_with_early_stopping(self, X_train, y_train, X_val, y_val):
        """Train XGBoost with early stopping"""
        
        model = xgb.XGBClassifier(
            n_estimators=1000,
            early_stopping_rounds=10,
            eval_metric='logloss',
            random_state=42
        )
        
        model.fit(
            X_train, y_train,
            eval_set=[(X_val, y_val)],
            verbose=False
        )
        
        return model

# Example hyperparameter tuning
classifiers = AdvancedClassifiers()

# XGBoost parameter grid
xgb_param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [3, 6, 9],
    'learning_rate': [0.01, 0.1, 0.2],
    'subsample': [0.8, 0.9, 1.0]
}

# Tune XGBoost
best_xgb, best_params = classifiers.hyperparameter_tuning(
    xgb.XGBClassifier(random_state=42),
    xgb_param_grid,
    X_train, y_train
)

print(f"Best XGBoost parameters: {best_params}")
```

### Regression Algorithms

```python
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import (
    LinearRegression, Ridge, Lasso, ElasticNet,
    BayesianRidge, HuberRegressor
)
from sklearn.svm import SVR
from sklearn.gaussian_process import GaussianProcessRegressor
import xgboost as xgb

class AdvancedRegressors:
    def __init__(self):
        self.models = {
            'linear': LinearRegression(),
            'ridge': Ridge(alpha=1.0),
            'lasso': Lasso(alpha=1.0),
            'elastic_net': ElasticNet(alpha=1.0, l1_ratio=0.5),
            'random_forest': RandomForestRegressor(n_estimators=100, random_state=42),
            'xgboost': xgb.XGBRegressor(n_estimators=100, random_state=42),
            'gradient_boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
            'svr': SVR(kernel='rbf', C=1.0),
            'gaussian_process': GaussianProcessRegressor(random_state=42),
            'bayesian_ridge': BayesianRidge(),
            'huber': HuberRegressor()
        }
    
    def regularization_path(self, X, y, model_type='ridge'):
        """Plot regularization path"""
        from sklearn.linear_model import ridge_path, lasso_path
        import matplotlib.pyplot as plt
        
        if model_type == 'ridge':
            alphas = np.logspace(-6, 6, 200)
            coefs, _ = ridge_path(X, y, alphas=alphas)
        elif model_type == 'lasso':
            alphas, coefs, _ = lasso_path(X, y)
        
        plt.figure(figsize=(10, 6))
        plt.plot(alphas, coefs.T)
        plt.xscale('log')
        plt.xlabel('Alpha')
        plt.ylabel('Coefficients')
        plt.title(f'{model_type.title()} Regularization Path')
        plt.show()
        
        return alphas, coefs
    
    def residual_analysis(self, model, X_test, y_test):
        """Perform residual analysis"""
        import matplotlib.pyplot as plt
        
        predictions = model.predict(X_test)
        residuals = y_test - predictions
        
        # Residual plots
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        # Residuals vs fitted
        axes[0, 0].scatter(predictions, residuals, alpha=0.6)
        axes[0, 0].axhline(y=0, color='r', linestyle='--')
        axes[0, 0].set_xlabel('Fitted Values')
        axes[0, 0].set_ylabel('Residuals')
        axes[0, 0].set_title('Residuals vs Fitted')
        
        # Q-Q plot
        from scipy import stats
        stats.probplot(residuals, dist="norm", plot=axes[0, 1])
        axes[0, 1].set_title('Q-Q Plot')
        
        # Histogram of residuals
        axes[1, 0].hist(residuals, bins=30, alpha=0.7)
        axes[1, 0].set_xlabel('Residuals')
        axes[1, 0].set_ylabel('Frequency')
        axes[1, 0].set_title('Histogram of Residuals')
        
        # Scale-location plot
        standardized_residuals = np.sqrt(np.abs(residuals / np.std(residuals)))
        axes[1, 1].scatter(predictions, standardized_residuals, alpha=0.6)
        axes[1, 1].set_xlabel('Fitted Values')
        axes[1, 1].set_ylabel('√|Standardized Residuals|')
        axes[1, 1].set_title('Scale-Location Plot')
        
        plt.tight_layout()
        plt.show()
        
        return residuals

# Example usage
regressors = AdvancedRegressors()

# Train models
trained_models = {}
for name, model in regressors.models.items():
    model.fit(X_train, y_train)
    trained_models[name] = model

# Evaluate models
results = {}
for name, model in trained_models.items():
    predictions = model.predict(X_test)
    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)
    r2 = model.score(X_test, y_test)
    
    results[name] = {
        'mse': mse,
        'rmse': rmse,
        'r2': r2
    }

# Plot regularization path
alphas, coefs = regressors.regularization_path(X_train, y_train, 'lasso')

# Residual analysis
residuals = regressors.residual_analysis(trained_models['random_forest'], X_test, y_test)
```

## Unsupervised Learning

### Clustering Algorithms

```python
from sklearn.cluster import (
    KMeans, DBSCAN, AgglomerativeClustering, 
    SpectralClustering, MeanShift
)
from sklearn.mixture import GaussianMixture
from sklearn.metrics import silhouette_score, adjusted_rand_score
import matplotlib.pyplot as plt

class ClusteringAnalysis:
    def __init__(self):
        self.models = {
            'kmeans': KMeans(n_clusters=3, random_state=42),
            'dbscan': DBSCAN(eps=0.5, min_samples=5),
            'hierarchical': AgglomerativeClustering(n_clusters=3),
            'spectral': SpectralClustering(n_clusters=3, random_state=42),
            'gaussian_mixture': GaussianMixture(n_components=3, random_state=42),
            'mean_shift': MeanShift()
        }
    
    def find_optimal_clusters(self, X, max_clusters=10):
        """Find optimal number of clusters using elbow method and silhouette analysis"""
        
        inertias = []
        silhouette_scores = []
        k_range = range(2, max_clusters + 1)
        
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42)
            cluster_labels = kmeans.fit_predict(X)
            
            inertias.append(kmeans.inertia_)
            silhouette_scores.append(silhouette_score(X, cluster_labels))
        
        # Plot results
        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        
        # Elbow plot
        axes[0].plot(k_range, inertias, 'bo-')
        axes[0].set_xlabel('Number of Clusters')
        axes[0].set_ylabel('Inertia')
        axes[0].set_title('Elbow Method')
        
        # Silhouette plot
        axes[1].plot(k_range, silhouette_scores, 'ro-')
        axes[1].set_xlabel('Number of Clusters')
        axes[1].set_ylabel('Silhouette Score')
        axes[1].set_title('Silhouette Analysis')
        
        plt.tight_layout()
        plt.show()
        
        # Find optimal k
        optimal_k = k_range[np.argmax(silhouette_scores)]
        
        return optimal_k, inertias, silhouette_scores
    
    def compare_clustering_methods(self, X):
        """Compare different clustering methods"""
        
        results = {}
        
        for name, model in self.models.items():
            try:
                if name == 'gaussian_mixture':
                    cluster_labels = model.fit_predict(X)
                else:
                    cluster_labels = model.fit_predict(X)
                
                # Calculate metrics
                if len(set(cluster_labels)) > 1:  # Check if clusters were found
                    silhouette = silhouette_score(X, cluster_labels)
                    n_clusters = len(set(cluster_labels)) - (1 if -1 in cluster_labels else 0)
                else:
                    silhouette = -1
                    n_clusters = 1
                
                results[name] = {
                    'labels': cluster_labels,
                    'silhouette_score': silhouette,
                    'n_clusters': n_clusters
                }
                
            except Exception as e:
                print(f"Error with {name}: {e}")
                results[name] = None
        
        return results
    
    def visualize_clusters(self, X, cluster_results, method='pca'):
        """Visualize clustering results"""
        
        if method == 'pca' and X.shape[1] > 2:
            from sklearn.decomposition import PCA
            pca = PCA(n_components=2)
            X_viz = pca.fit_transform(X)
        else:
            X_viz = X[:, :2]  # Use first two features
        
        n_methods = len([r for r in cluster_results.values() if r is not None])
        cols = min(3, n_methods)
        rows = (n_methods + cols - 1) // cols
        
        fig, axes = plt.subplots(rows, cols, figsize=(15, 5*rows))
        if rows == 1:
            axes = axes.reshape(1, -1)
        
        plot_idx = 0
        for name, result in cluster_results.items():
            if result is not None:
                row = plot_idx // cols
                col = plot_idx % cols
                
                scatter = axes[row, col].scatter(
                    X_viz[:, 0], X_viz[:, 1], 
                    c=result['labels'], 
                    cmap='viridis', 
                    alpha=0.6
                )
                
                axes[row, col].set_title(
                    f'{name}\nClusters: {result["n_clusters"]}, '
                    f'Silhouette: {result["silhouette_score"]:.3f}'
                )
                
                plot_idx += 1
        
        # Hide empty subplots
        for i in range(plot_idx, rows * cols):
            row = i // cols
            col = i % cols
            axes[row, col].set_visible(False)
        
        plt.tight_layout()
        plt.show()

# Example usage
clustering = ClusteringAnalysis()

# Find optimal number of clusters
optimal_k, inertias, silhouette_scores = clustering.find_optimal_clusters(X_scaled)

# Compare clustering methods
cluster_results = clustering.compare_clustering_methods(X_scaled)

# Visualize results
clustering.visualize_clusters(X_scaled, cluster_results)
```

### Dimensionality Reduction

```python
from sklearn.decomposition import PCA, TruncatedSVD, FastICA
from sklearn.manifold import TSNE, MDS, Isomap
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
import umap

class DimensionalityReduction:
    def __init__(self):
        self.methods = {
            'pca': PCA(n_components=2),
            'svd': TruncatedSVD(n_components=2),
            'ica': FastICA(n_components=2, random_state=42),
            'tsne': TSNE(n_components=2, random_state=42),
            'mds': MDS(n_components=2, random_state=42),
            'isomap': Isomap(n_components=2),
            'umap': umap.UMAP(n_components=2, random_state=42)
        }
    
    def compare_methods(self, X, y=None):
        """Compare different dimensionality reduction methods"""
        
        results = {}
        
        for name, method in self.methods.items():
            try:
                if name == 'lda' and y is not None:
                    # LDA requires labels
                    lda = LinearDiscriminantAnalysis(n_components=min(2, len(np.unique(y))-1))
                    X_reduced = lda.fit_transform(X, y)
                else:
                    X_reduced = method.fit_transform(X)
                
                results[name] = {
                    'X_reduced': X_reduced,
                    'method': method
                }
                
            except Exception as e:
                print(f"Error with {name}: {e}")
                results[name] = None
        
        return results
    
    def visualize_reductions(self, results, y=None, title_prefix=""):
        """Visualize dimensionality reduction results"""
        
        n_methods = len([r for r in results.values() if r is not None])
        cols = 3
        rows = (n_methods + cols - 1) // cols
        
        fig, axes = plt.subplots(rows, cols, figsize=(15, 5*rows))
        if rows == 1:
            axes = axes.reshape(1, -1)
        
        plot_idx = 0
        for name, result in results.items():
            if result is not None:
                row = plot_idx // cols
                col = plot_idx % cols
                
                X_reduced = result['X_reduced']
                
                if y is not None:
                    scatter = axes[row, col].scatter(
                        X_reduced[:, 0], X_reduced[:, 1], 
                        c=y, cmap='viridis', alpha=0.6
                    )
                    plt.colorbar(scatter, ax=axes[row, col])
                else:
                    axes[row, col].scatter(
                        X_reduced[:, 0], X_reduced[:, 1], 
                        alpha=0.6
                    )
                
                axes[row, col].set_title(f'{title_prefix}{name.upper()}')
                axes[row, col].set_xlabel('Component 1')
                axes[row, col].set_ylabel('Component 2')
                
                plot_idx += 1
        
        # Hide empty subplots
        for i in range(plot_idx, rows * cols):
            row = i // cols
            col = i % cols
            axes[row, col].set_visible(False)
        
        plt.tight_layout()
        plt.show()
    
    def explained_variance_analysis(self, X, max_components=10):
        """Analyze explained variance for PCA"""
        
        pca = PCA(n_components=min(max_components, X.shape[1]))
        pca.fit(X)
        
        # Plot explained variance
        plt.figure(figsize=(10, 6))
        
        # Individual explained variance
        plt.subplot(1, 2, 1)
        plt.plot(range(1, len(pca.explained_variance_ratio_) + 1), 
                pca.explained_variance_ratio_, 'bo-')
        plt.xlabel('Principal Component')
        plt.ylabel('Explained Variance Ratio')
        plt.title('Individual Explained Variance')
        
        # Cumulative explained variance
        plt.subplot(1, 2, 2)
        cumsum_variance = np.cumsum(pca.explained_variance_ratio_)
        plt.plot(range(1, len(cumsum_variance) + 1), cumsum_variance, 'ro-')
        plt.xlabel('Number of Components')
        plt.ylabel('Cumulative Explained Variance')
        plt.title('Cumulative Explained Variance')
        plt.axhline(y=0.95, color='k', linestyle='--', label='95% variance')
        plt.legend()
        
        plt.tight_layout()
        plt.show()
        
        return pca.explained_variance_ratio_, cumsum_variance

# Example usage
dim_reduction = DimensionalityReduction()

# Compare dimensionality reduction methods
reduction_results = dim_reduction.compare_methods(X_scaled, y)

# Visualize results
dim_reduction.visualize_reductions(reduction_results, y, "DR Method: ")

# Explained variance analysis
explained_var, cumsum_var = dim_reduction.explained_variance_analysis(X_scaled)
```

## Model Evaluation

### Advanced Evaluation Metrics

```python
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, roc_curve, precision_recall_curve,
    confusion_matrix, classification_report,
    mean_absolute_error, mean_squared_error, r2_score
)
import seaborn as sns

class ModelEvaluator:
    def __init__(self):
        pass
    
    def classification_metrics(self, y_true, y_pred, y_proba=None, labels=None):
        """Comprehensive classification evaluation"""
        
        # Basic metrics
        metrics = {
            'accuracy': accuracy_score(y_true, y_pred),
            'precision': precision_score(y_true, y_pred, average='weighted'),
            'recall': recall_score(y_true, y_pred, average='weighted'),
            'f1': f1_score(y_true, y_pred, average='weighted')
        }
        
        # Add AUC if probabilities provided
        if y_proba is not None:
            if len(np.unique(y_true)) == 2:  # Binary classification
                metrics['auc'] = roc_auc_score(y_true, y_proba[:, 1])
            else:  # Multi-class
                metrics['auc'] = roc_auc_score(y_true, y_proba, multi_class='ovr')
        
        return metrics
    
    def plot_confusion_matrix(self, y_true, y_pred, labels=None, normalize=False):
        """Plot confusion matrix"""
        
        cm = confusion_matrix(y_true, y_pred)
        
        if normalize:
            cm = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]
            fmt = '.2f'
        else:
            fmt = 'd'
        
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt=fmt, cmap='Blues',
                   xticklabels=labels, yticklabels=labels)
        plt.xlabel('Predicted')
        plt.ylabel('Actual')
        plt.title('Confusion Matrix')
        plt.show()
        
        return cm
    
    def plot_roc_curves(self, y_true, y_probas, model_names):
        """Plot ROC curves for multiple models"""
        
        plt.figure(figsize=(10, 8))
        
        for i, (y_proba, name) in enumerate(zip(y_probas, model_names)):
            if len(np.unique(y_true)) == 2:  # Binary classification
                fpr, tpr, _ = roc_curve(y_true, y_proba[:, 1])
                auc = roc_auc_score(y_true, y_proba[:, 1])
                plt.plot(fpr, tpr, label=f'{name} (AUC = {auc:.3f})')
        
        plt.plot([0, 1], [0, 1], 'k--', label='Random')
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('ROC Curves')
        plt.legend()
        plt.show()
    
    def plot_precision_recall_curves(self, y_true, y_probas, model_names):
        """Plot precision-recall curves"""
        
        plt.figure(figsize=(10, 8))
        
        for y_proba, name in zip(y_probas, model_names):
            if len(np.unique(y_true)) == 2:  # Binary classification
                precision, recall, _ = precision_recall_curve(y_true, y_proba[:, 1])
                plt.plot(recall, precision, label=name)
        
        plt.xlabel('Recall')
        plt.ylabel('Precision')
        plt.title('Precision-Recall Curves')
        plt.legend()
        plt.show()
    
    def cross_validation_analysis(self, model, X, y, cv=5, scoring=['accuracy', 'precision', 'recall', 'f1']):
        """Comprehensive cross-validation analysis"""
        from sklearn.model_selection import cross_validate
        
        cv_results = cross_validate(model, X, y, cv=cv, scoring=scoring, return_train_score=True)
        
        # Create results dataframe
        results_df = pd.DataFrame({
            metric: {
                'train_mean': cv_results[f'train_{metric}'].mean(),
                'train_std': cv_results[f'train_{metric}'].std(),
                'test_mean': cv_results[f'test_{metric}'].mean(),
                'test_std': cv_results[f'test_{metric}'].std()
            }
            for metric in scoring
        }).T
        
        return results_df, cv_results
    
    def learning_curves(self, model, X, y, train_sizes=None):
        """Plot learning curves"""
        from sklearn.model_selection import learning_curve
        
        if train_sizes is None:
            train_sizes = np.linspace(0.1, 1.0, 10)
        
        train_sizes, train_scores, val_scores = learning_curve(
            model, X, y, train_sizes=train_sizes, cv=5, 
            scoring='accuracy', random_state=42
        )
        
        # Calculate means and stds
        train_mean = np.mean(train_scores, axis=1)
        train_std = np.std(train_scores, axis=1)
        val_mean = np.mean(val_scores, axis=1)
        val_std = np.std(val_scores, axis=1)
        
        # Plot
        plt.figure(figsize=(10, 6))
        plt.fill_between(train_sizes, train_mean - train_std, train_mean + train_std, alpha=0.1, color='blue')
        plt.fill_between(train_sizes, val_mean - val_std, val_mean + val_std, alpha=0.1, color='red')
        plt.plot(train_sizes, train_mean, 'o-', color='blue', label='Training Score')
        plt.plot(train_sizes, val_mean, 'o-', color='red', label='Validation Score')
        plt.xlabel('Training Set Size')
        plt.ylabel('Accuracy Score')
        plt.title('Learning Curves')
        plt.legend()
        plt.show()
        
        return train_sizes, train_scores, val_scores

# Example usage
evaluator = ModelEvaluator()

# Evaluate classification models
y_pred = trained_models['random_forest'].predict(X_test)
y_proba = trained_models['random_forest'].predict_proba(X_test)

metrics = evaluator.classification_metrics(y_test, y_pred, y_proba)
print("Classification Metrics:", metrics)

# Plot confusion matrix
cm = evaluator.plot_confusion_matrix(y_test, y_pred)

# Cross-validation analysis
cv_results, _ = evaluator.cross_validation_analysis(
    RandomForestClassifier(random_state=42), 
    X_train, y_train
)
print("CV Results:\n", cv_results)

# Learning curves
evaluator.learning_curves(RandomForestClassifier(random_state=42), X_train, y_train)
```

## Resources

### Essential Libraries Installation

```python
# Core ML libraries
"""
pip install scikit-learn pandas numpy matplotlib seaborn
pip install xgboost lightgbm catboost
pip install tensorflow torch torchvision
pip install umap-learn
"""

# Specialized libraries
"""
pip install imbalanced-learn  # Handling imbalanced datasets
pip install shap lime  # Model interpretability
pip install optuna hyperopt  # Hyperparameter optimization
pip install mlflow wandb  # Experiment tracking
"""
```

### Books and Courses
- "Hands-On Machine Learning" by Aurélien Géron
- "The Elements of Statistical Learning" by Hastie, Tibshirani, and Friedman
- "Pattern Recognition and Machine Learning" by Christopher Bishop
- Andrew Ng's Machine Learning Course (Coursera)
- Fast.ai Machine Learning Course

### Datasets for Practice
- **Iris**: Classification basics
- **Boston Housing**: Regression
- **Titanic**: Feature engineering
- **MNIST**: Image classification
- **Wine Quality**: Multi-class classification
- **Adult Income**: Imbalanced classification

### Advanced Topics
- **Ensemble Methods**: Bagging, boosting, stacking
- **Deep Learning**: Neural networks, CNNs, RNNs
- **Time Series**: ARIMA, LSTM, Prophet
- **Reinforcement Learning**: Q-learning, policy gradients
- **AutoML**: Automated machine learning pipelines

---

*See also: [Deep Learning](../../../../ai/deep-learning/), [Data Analysis](../../../../data-analysis/), [Mathematics](../../../../computer-science/mathematics/)*