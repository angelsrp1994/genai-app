# Kubernetes installation steps

After you deployed the cluster, you need to install the AWS Load Balancer Controller and the Gateway API CRDs.

```bash
kubectl apply -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.3.0/standard-install.yaml
kubectl apply -f https://raw.githubusercontent.com/kubernetes-sigs/aws-load-balancer-controller/refs/heads/main/config/crd/gateway/gateway-crds.yaml
```

Then  you need to create the IRSA service account for the AWS Load Balancer Controller:

```bash
curl -o iam-policy.json https://raw.githubusercontent.com/kubernetes-sigs/aws-load-balancer-controller/v3.1.0/docs/install/iam_policy.json

aws iam create-policy \
  --policy-name AWSLoadBalancerControllerIAMPolicy \
  --policy-document file://iam-policy.json

eksctl create iamserviceaccount \
  --cluster=<CLUSTER_NAME> \
  --namespace=kube-system \
  --name=aws-load-balancer-controller \
  --attach-policy-arn=arn:aws:iam::<ACCOUNT_ID>:policy/AWSLoadBalancerControllerIAMPolicy \
  --region=<REGION> \
  --approve
```

Finally you can install the AWS Load Balancer Controller with Gateway API support:

```bash
helm repo add eks https://aws.github.io/eks-charts
helm repo update

helm install aws-load-balancer-controller eks/aws-load-balancer-controller \
  -n kube-system \
  --set clusterName=<CLUSTER_NAME> \
  --set region=<REGION> \
  --set vpcId=<VPC_ID> \
  --set enableGatewayAPI=true \
  --set serviceAccount.create=false \
  --set serviceAccount.name=aws-load-balancer-controller \
  --set controllerConfig.featureGates.ALBGatewayAPI=true
```

## Installing the application

To install the application, you can use the provided Kubernetes manifests in the `kubernetes` directory. The manifests include the deployment, service, and Gateway API resources needed to run the application.

```bash
kubectl apply -f kubernetes/vllm.yaml
```

Or if you want to install using the helm chart:

```bash
helm install genai-app ./kubernetes/helm
```

## Post installation

To retrieve the URL of the application, you can use the following command:

```bash
aws elbv2 describe-load-balancers --query "LoadBalancers[?contains(LoadBalancerName,'vllm')].[LoadBalancerName,Scheme,DNSName,State.Code]" --output table
```

This command will list the load balancers in your AWS account and filter for those that contain "vllm" in their name, showing the load balancer name, scheme, DNS name, and state. You can use the DNS name to access the application.
