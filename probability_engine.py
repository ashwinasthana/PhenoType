"""
Probability engine for geo-trait distribution calculation.
"""
import json
import numpy as np


class ProbabilityEngine:
    """Calculates regional probability distributions based on phenotype traits."""
    
    def __init__(self, dataset_path='phenotype_data.json'):
        """
        Initialize probability engine with phenotype dataset.
        
        Args:
            dataset_path: Path to phenotype distribution JSON
        """
        with open(dataset_path, 'r') as f:
            self.dataset = json.load(f)
        
        self.regions = list(self.dataset.keys())
    
    def calculate_probabilities(self, traits):
        """
        Calculate probability distribution across regions.
        
        Args:
            traits: Dictionary of extracted phenotype traits
            
        Returns:
            dict: {region: probability} normalized to 100%
        """
        scores = {}
        
        for region, region_data in self.dataset.items():
            score = 0
            weight_sum = 0
            
            # Skin tone match (weight: 2.0)
            if traits['skin_tone'] in region_data['skin_tone']:
                score += 2.0
            weight_sum += 2.0
            
            # Eye color match (weight: 1.5)
            if traits['eye_color'] in region_data['eye_colors']:
                score += 1.5
            weight_sum += 1.5
            
            # Nose width ratio (weight: 1.0)
            nose_range = region_data['nose_width_ratio']
            if nose_range[0] <= traits['nose_width_ratio'] <= nose_range[1]:
                score += 1.0
            else:
                # Partial score based on distance
                distance = min(abs(traits['nose_width_ratio'] - nose_range[0]),
                             abs(traits['nose_width_ratio'] - nose_range[1]))
                score += max(0, 1.0 - distance * 5)
            weight_sum += 1.0
            
            # Nose length ratio (weight: 0.8)
            nose_len_range = region_data['nose_length_ratio']
            if nose_len_range[0] <= traits['nose_length_ratio'] <= nose_len_range[1]:
                score += 0.8
            else:
                distance = min(abs(traits['nose_length_ratio'] - nose_len_range[0]),
                             abs(traits['nose_length_ratio'] - nose_len_range[1]))
                score += max(0, 0.8 - distance * 4)
            weight_sum += 0.8
            
            # Lip fullness (weight: 1.0)
            lip_range = region_data['lip_fullness']
            if lip_range[0] <= traits['lip_fullness'] <= lip_range[1]:
                score += 1.0
            else:
                distance = min(abs(traits['lip_fullness'] - lip_range[0]),
                             abs(traits['lip_fullness'] - lip_range[1]))
                score += max(0, 1.0 - distance * 3)
            weight_sum += 1.0
            
            # Face shape match (weight: 0.7)
            if traits['face_shape'] in region_data['face_shape']:
                score += 0.7
            weight_sum += 0.7
            
            # Normalize score
            scores[region] = score / weight_sum if weight_sum > 0 else 0
        
        # Convert to probabilities (softmax-like)
        scores_array = np.array(list(scores.values()))
        exp_scores = np.exp(scores_array * 5)  # Temperature scaling
        probabilities = exp_scores / np.sum(exp_scores)
        
        # Create probability dictionary
        prob_dict = {region: prob * 100 for region, prob in zip(self.regions, probabilities)}
        
        # Sort by probability
        prob_dict = dict(sorted(prob_dict.items(), key=lambda x: x[1], reverse=True))
        
        return prob_dict
