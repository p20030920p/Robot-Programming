// Copyright (c) 2026 p20030920p and zfyyyyy
// SPDX-License-Identifier: MIT

#ifndef ALGO_CORE__GRAPH__ASTAR_HPP_
#define ALGO_CORE__GRAPH__ASTAR_HPP_

#include <string>

#include "algo_core/grid_planner.hpp"

namespace algo_core
{

/// Which priority function the shared grid-search skeleton uses.
enum class SearchStrategy
{
  AStar,            ///< f = g + h
  Dijkstra,         ///< f = g
};

/// A* and Dijkstra share the same grid, traversal costs and queue.
/// A* adds the distance heuristic to the queue priority.
class AstarPlanner : public GridPlanner
{
public:
  AstarPlanner(SearchStrategy strategy, std::string algo_name);

  std::string name() const override {return algo_name_;}

  PlanResult plan(const CostGrid & grid, const Pose2D & start, const Pose2D & goal) override;

private:
  SearchStrategy strategy_;
  std::string algo_name_;
};

class AStarPlanner final : public AstarPlanner
{
public:
  AStarPlanner() : AstarPlanner(SearchStrategy::AStar, "astar") {}
};

class DijkstraPlanner final : public AstarPlanner
{
public:
  DijkstraPlanner() : AstarPlanner(SearchStrategy::Dijkstra, "dijkstra") {}
};

}  // namespace algo_core

#endif  // ALGO_CORE__GRAPH__ASTAR_HPP_
