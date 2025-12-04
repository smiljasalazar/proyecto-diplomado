# -*- coding: utf-8 -*-
"""
Utilidades para el modelo de triaje Zero-Shot
Utilities for Zero-Shot Triage Model
"""

import streamlit as st
from transformers import pipeline
from typing import List, Dict, Any


# Default labels in Spanish
DEFAULT_LABELS_ES = [
    "Urgencia Vital (Roja)",
    "Consulta Administrativa",
    "Renovación de Receta",
    "Consulta Médica No Urgente"
]

# Default labels in English
DEFAULT_LABELS_EN = [
    "Vital Emergency (Red)",
    "Administrative Inquiry",
    "Prescription Renewal",
    "Non-Urgent Medical Consultation"
]

# Example messages in Spanish
EXAMPLE_MESSAGES_ES = [
    "Tengo un dolor muy fuerte en el pecho y se me duerme el brazo izquierdo",
    "Hola, necesito saber si el doctor Martinez atiende los jueves",
    "Se me acabó la pastilla de la presión, necesito la receta para comprarla",
    "Mi hijo tiene fiebre de 38 desde ayer y llora mucho, pero come bien"
]

# Example messages in English
EXAMPLE_MESSAGES_EN = [
    "I have very strong chest pain and my left arm is getting numb",
    "Hello, I need to know if Dr. Martínez sees patients on Thursdays",
    "I ran out of my blood pressure medication and I need the prescription to buy more",
    "My child has had a 38°C fever since yesterday and cries a lot, but is eating well"
]


@st.cache_resource
def load_model():
    """
    Load the mDeBERTa zero-shot classification model.
    Uses Streamlit caching to avoid reloading on every interaction.
    
    Returns:
        pipeline: Hugging Face pipeline for zero-shot classification
    """
    try:
        model = pipeline(
            "zero-shot-classification",
            model="MoritzLaurer/mDeBERTa-v3-base-mnli-xnli"
        )
        return model
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None


def classify_message(
    model,
    message: str,
    labels: List[str],
    multi_label: bool = False
) -> Dict[str, Any]:
    """
    Classify a single patient message using zero-shot classification.
    
    Args:
        model: The loaded classification pipeline
        message: Patient message to classify
        labels: List of possible label categories
        multi_label: Whether to use multi-label classification
        
    Returns:
        Dictionary with 'labels' and 'scores' keys
    """
    if not message or not message.strip():
        return {"labels": [], "scores": []}
    
    if not labels or len(labels) < 2:
        return {"labels": [], "scores": []}
    
    try:
        result = model(message, labels, multi_label=multi_label)
        return result
    except Exception as e:
        st.error(f"Error during classification: {str(e)}")
        return {"labels": [], "scores": []}


def classify_batch(
    model,
    messages: List[str],
    labels: List[str],
    multi_label: bool = False
) -> List[Dict[str, Any]]:
    """
    Classify multiple patient messages.
    
    Args:
        model: The loaded classification pipeline
        messages: List of patient messages to classify
        labels: List of possible label categories
        multi_label: Whether to use multi-label classification
        
    Returns:
        List of dictionaries with classification results
    """
    results = []
    for message in messages:
        result = classify_message(model, message, labels, multi_label)
        results.append(result)
    return results


def format_result_for_display(result: Dict[str, Any], threshold: float = 0.5) -> Dict[str, Any]:
    """
    Format classification result for user-friendly display.
    
    Args:
        result: Raw classification result
        threshold: Confidence threshold for highlighting
        
    Returns:
        Formatted result with additional metadata
    """
    if not result or not result.get("labels"):
        return {
            "top_label": "N/A",
            "top_score": 0.0,
            "above_threshold": False,
            "all_results": []
        }
    
    top_label = result["labels"][0]
    top_score = result["scores"][0]
    
    all_results = [
        {"label": label, "score": score}
        for label, score in zip(result["labels"], result["scores"])
    ]
    
    return {
        "top_label": top_label,
        "top_score": top_score,
        "above_threshold": top_score >= threshold,
        "all_results": all_results
    }


def get_confidence_color(score: float) -> str:
    """
    Get color based on confidence score.
    
    Args:
        score: Confidence score (0.0 to 1.0)
        
    Returns:
        Color string for visualization
    """
    if score >= 0.7:
        return "#28a745"  # Green - High confidence
    elif score >= 0.4:
        return "#ffc107"  # Yellow - Medium confidence
    else:
        return "#dc3545"  # Red - Low confidence
