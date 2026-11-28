.. _collaborative-filtering:

Collaborative Filtering
=======================

Overview
--------

Collaborative filtering recommends items by learning from patterns in user-item
interactions. If people with similar histories tend to like the same items, or
if users who liked one item also liked another, those relationships can help
rank unseen items. The method can work without detailed item descriptions, but
it depends on having useful interaction data.

.. figure:: ../assets/collaborative-filtering-mechanics.svg
   :alt: Sparse user-item rating matrix with a missing target rating, showing user-based and item-based collaborative filtering paths that estimate it from similar histories.
   :align: center
   :width: 100%
   :class: topic-infographic

   Similar users or similar items provide evidence for estimating an unseen
   user-item interaction.

Interaction Data
----------------

Represent the available evidence as a user-item matrix :math:`R`. A cell
:math:`r_{ui}` may hold an explicit rating, or it may represent implicit
feedback such as a view, purchase, save, or play. The matrix is usually sparse:
most users have interacted with only a small fraction of the catalog.

For explicit ratings, the observed value expresses preference directly. For
implicit feedback, an observed action is weaker evidence: a view does not
necessarily mean the user liked the item. Systems often combine positive
actions with confidence weights and carefully chosen negative or unobserved
examples.

Two Neighborhood Approaches
---------------------------

User-based filtering finds users with interaction histories similar to the
active user, then uses their ratings or actions to score candidate items. A
common rating prediction is a similarity-weighted deviation from neighbors'
average ratings:

.. math::

   \hat{r}_{ui} = \bar{r}_u + \frac{\sum_{v \in N_k(u)} s(u,v)(r_{vi} - \bar{r}_v)}{\sum_{v \in N_k(u)} |s(u,v)|}

Item-based filtering finds items that tend to receive similar feedback and
uses the active user's known interactions with those items to estimate a
candidate score:

.. math::

   \hat{r}_{ui} = \frac{\sum_{j \in N_k(i;u)} s(i,j)r_{uj}}{\sum_{j \in N_k(i;u)} |s(i,j)|}

Here, :math:`s` is a similarity measure and :math:`N_k` is a selected
neighborhood. Similarity may be calculated with centered cosine similarity,
Pearson correlation, or another measure suitable for the feedback data. The
neighborhood should use only interactions available at the prediction time.

Latent-Factor Models
--------------------

Matrix factorization represents users and items with compact latent vectors.
In a simplified form, it approximates the rating matrix with
:math:`R \approx P Q^T`, where each row of :math:`P` represents a user and each
row of :math:`Q` represents an item. A rating model can also include global and
per-user or per-item biases:

.. math::

   \hat{r}_{ui} = \mu + b_u + b_i + \mathbf{p}_u^T \mathbf{q}_i

The global mean :math:`\mu` and user/item biases :math:`b_u`, :math:`b_i` can
capture broad rating tendencies. Latent factors encode recurring patterns
learned from interactions; their dimensions do not automatically correspond to
human-readable attributes. Training uses observed interactions rather than
filling every blank cell first. Regularization helps prevent the factors from
memorizing sparse observations.

Candidate Generation and Ranking
---------------------------------

In a production recommender, collaborative filtering may generate candidates,
score them, or do both. A practical workflow is:

#. Define what counts as an interaction and retain timestamps, event types, and
   relevant context.
#. Split data by time when future interactions must not influence past
   recommendations.
#. Train a neighborhood or latent-factor model on interactions available in
   each training window.
#. Generate candidate items, remove items the user cannot or should not receive,
   and rank the remaining items by predicted utility.
#. Evaluate ranking quality with measures such as Recall@K or NDCG@K, then use
   online experiments and product outcomes to assess real impact.

The complete serving workflow, including chronological interaction logs,
feature preparation, model training, API scoring, and feedback capture, is
covered in :doc:`the recommendation system case study <data_and_model_training>`.

Limitations and Mitigations
---------------------------

* **Cold start:** New users and items have few or no interactions. Use popularity
  or editorial fallbacks, ask for initial preferences, and incorporate item or
  user context where appropriate.
* **Sparse and noisy feedback:** Treat missing interactions as unknown rather
  than automatically negative. Filter bot activity and account for confidence
  differences between actions.
* **Popularity bias:** Frequently interacted items can dominate. Monitor
  catalog coverage and consider diversity or freshness constraints in ranking.
* **Temporal change:** Preferences and catalogs evolve. Use time-aware splits,
  recent interactions, and monitoring to detect stale recommendations.
* **Exposure bias:** The system observes reactions only to items that were
  shown. Log exposures and interpret offline comparisons carefully.

Related Topics
--------------

* :doc:`Ensemble Learning <ensemble_learning>` for bagging, boosting, and
  stacking strategies.
* :doc:`Model Development and Selection <model_development>` for leakage-safe
  data splits and validation.
* :doc:`Evaluate Predictive Models <../model_evaluation>` for ranking and
  classification metrics.
* :doc:`Machine Learning <index>` for the broader algorithm and learning
  paradigm overview.
