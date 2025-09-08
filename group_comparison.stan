
data {
  int<lower=0> n;
  int<lower=0> n_groups;
  array[n] int<lower=1, upper=n_groups> group;
  vector[n] y;
}

parameters {
  vector[n_groups] mu;
  vector<lower=0>[n_groups] sigma;
}

model {
  // Priors
  mu ~ normal(0, 10);
  sigma ~ cauchy(0, 5);
  
  // Likelihood
  for (i in 1:n) {
    y[i] ~ normal(mu[group[i]], sigma[group[i]]);
  }
}

generated quantities {
  // Pairwise differences (comparing to first group)
  vector[n_groups-1] diff_mu;
  vector[n_groups-1] diff_sigma;
  vector[n_groups-1] cohen_d;
  
  for (i in 1:(n_groups-1)) {
    diff_mu[i] = mu[i+1] - mu[1];
    diff_sigma[i] = sigma[i+1] - sigma[1];
    cohen_d[i] = diff_mu[i] / sqrt((sigma[1]^2 + sigma[i+1]^2) / 2);
  }
}

