import os
import json
import cv2
import requests
from botocore.exceptions import ClientError
import numpy as np
from detectron2.config import get_cfg
from detectron2.engine import DefaultPredictor
from pathlib import Path

config = "model/model_config.yml"
model = "model/model.pth"

cfg = get_cfg()

cfg.merge_from_file(config)
cfg.MODEL.WEIGHTS = model
cfg.MODEL.ROI_HEADS.SCORE_THRESH_TEST = 0.3

predictor = DefaultPredictor(cfg)

def lambda_handler(event, context):
    data = json.loads(event["body"])
    presigned_url = data["url"]
    #presigned_url = event['body']['url']

    response = requests.get(presigned_url)

    img = cv2.imdecode(np.fromstring(bytes(response.content), np.uint8), 1)
    output = predictor(img)

    predictions = output["instances"].to("cpu")
    pred_boxes = predictions.pred_boxes.tensor.numpy() if predictions.has("pred_boxes") else None
    scores = predictions.scores.numpy() if predictions.has("scores") else None
    pred_classes = predictions.pred_classes.numpy() if predictions.has("pred_classes") else None

    response_dict = {'pred_classes': pred_classes.tolist(), 'scores': scores.tolist(), 'pred_boxes': pred_boxes.tolist()}
    print(response_dict)
    
    return {
        "statusCode": 200,
        "body": json.dumps(response_dict)
    }
